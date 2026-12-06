#!/usr/bin/env python3
"""
Skill Uploader for Anthropic API

Upload and manage custom skills for Claude's code execution environment.
Supports creating new skills and updating existing skills with new versions.
"""

import argparse
import sys
from pathlib import Path

from dotenv import load_dotenv
import anthropic

# Load .env from project root
load_dotenv(Path(__file__).parent.parent / ".env")


def create_skill(client: anthropic.Anthropic, zip_path: Path, display_title: str) -> dict:
    """
    Create a new skill from a zip file.

    Args:
        client: Anthropic client instance
        zip_path: Path to the skill zip file
        display_title: Human-readable title for the skill

    Returns:
        dict with skill_id and version
    """
    with open(zip_path, "rb") as f:
        skill = client.beta.skills.create(
            display_title=display_title,
            files=[("skill.zip", f)],
            betas=["skills-2025-10-02"]
        )

    return {
        "skill_id": skill.id,
        "version": skill.latest_version,
        "display_title": skill.display_title,
        "created_at": skill.created_at
    }


def update_skill(client: anthropic.Anthropic, skill_id: str, zip_path: Path) -> dict:
    """
    Update an existing skill with a new version.

    Args:
        client: Anthropic client instance
        skill_id: The ID of the existing skill to update
        zip_path: Path to the updated skill zip file

    Returns:
        dict with skill_id and new version
    """
    with open(zip_path, "rb") as f:
        version = client.beta.skills.versions.create(
            skill_id=skill_id,
            files=[("skill.zip", f)],
            betas=["skills-2025-10-02"]
        )

    return {
        "skill_id": skill_id,
        "version": version.version,
        "created_at": version.created_at
    }


def list_skills(client: anthropic.Anthropic, source: str = None) -> list:
    """
    List all available skills.

    Args:
        client: Anthropic client instance
        source: Filter by source ('custom', 'anthropic', or None for all)

    Returns:
        List of skill dictionaries
    """
    kwargs = {"betas": ["skills-2025-10-02"]}
    if source:
        kwargs["source"] = source

    skills = client.beta.skills.list(**kwargs)

    return [
        {
            "skill_id": skill.id,
            "display_title": skill.display_title,
            "source": skill.source,
            "latest_version": skill.latest_version,
            "created_at": skill.created_at
        }
        for skill in skills.data
    ]


def get_skill(client: anthropic.Anthropic, skill_id: str) -> dict:
    """
    Get details about a specific skill.

    Args:
        client: Anthropic client instance
        skill_id: The ID of the skill to retrieve

    Returns:
        Skill details dictionary
    """
    skill = client.beta.skills.retrieve(
        skill_id=skill_id,
        betas=["skills-2025-10-02"]
    )

    return {
        "skill_id": skill.id,
        "display_title": skill.display_title,
        "source": skill.source,
        "latest_version": skill.latest_version,
        "created_at": skill.created_at
    }


def delete_skill(client: anthropic.Anthropic, skill_id: str, force: bool = False) -> bool:
    """
    Delete a skill and optionally all its versions.

    Args:
        client: Anthropic client instance
        skill_id: The ID of the skill to delete
        force: If True, delete all versions first

    Returns:
        True if deletion was successful
    """
    if force:
        # Delete all versions first
        versions = client.beta.skills.versions.list(
            skill_id=skill_id,
            betas=["skills-2025-10-02"]
        )

        for version in versions.data:
            client.beta.skills.versions.delete(
                skill_id=skill_id,
                version=version.version,
                betas=["skills-2025-10-02"]
            )

    client.beta.skills.delete(
        skill_id=skill_id,
        betas=["skills-2025-10-02"]
    )

    return True


def main():
    parser = argparse.ArgumentParser(
        description="Upload and manage Anthropic skills",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Create a new skill
  python skill_uploader.py create --zip dist/edit-crisp.zip --title "Crisp"

  # Update an existing skill
  python skill_uploader.py update --skill-id skill_01AbCdEf... --zip dist/edit-crisp.zip

  # List all custom skills
  python skill_uploader.py list --source custom

  # Get skill details
  python skill_uploader.py get --skill-id skill_01AbCdEf...

  # Delete a skill (with all versions)
  python skill_uploader.py delete --skill-id skill_01AbCdEf... --force
        """
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # Create command
    create_parser = subparsers.add_parser("create", help="Create a new skill")
    create_parser.add_argument("--zip", "-z", type=Path, required=True,
                               help="Path to the skill zip file")
    create_parser.add_argument("--title", "-t", type=str, required=True,
                               help="Display title for the skill")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update an existing skill")
    update_parser.add_argument("--skill-id", "-s", type=str, required=True,
                               help="ID of the skill to update")
    update_parser.add_argument("--zip", "-z", type=Path, required=True,
                               help="Path to the updated skill zip file")

    # List command
    list_parser = subparsers.add_parser("list", help="List available skills")
    list_parser.add_argument("--source", choices=["custom", "anthropic"],
                             help="Filter by skill source")

    # Get command
    get_parser = subparsers.add_parser("get", help="Get skill details")
    get_parser.add_argument("--skill-id", "-s", type=str, required=True,
                            help="ID of the skill to retrieve")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a skill")
    delete_parser.add_argument("--skill-id", "-s", type=str, required=True,
                               help="ID of the skill to delete")
    delete_parser.add_argument("--force", "-f", action="store_true",
                               help="Delete all versions before deleting skill")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Initialize client
    client = anthropic.Anthropic()

    try:
        if args.command == "create":
            if not args.zip.exists():
                print(f"Error: Zip file not found: {args.zip}")
                sys.exit(1)

            result = create_skill(client, args.zip, args.title)
            print(f"Skill created successfully!")
            print(f"  Skill ID: {result['skill_id']}")
            print(f"  Version: {result['version']}")
            print(f"  Title: {result['display_title']}")

        elif args.command == "update":
            if not args.zip.exists():
                print(f"Error: Zip file not found: {args.zip}")
                sys.exit(1)

            result = update_skill(client, args.skill_id, args.zip)
            print(f"Skill updated successfully!")
            print(f"  Skill ID: {result['skill_id']}")
            print(f"  New Version: {result['version']}")

        elif args.command == "list":
            skills = list_skills(client, args.source)
            if not skills:
                print("No skills found.")
            else:
                print(f"Found {len(skills)} skill(s):\n")
                for skill in skills:
                    print(f"  {skill['display_title']}")
                    print(f"    ID: {skill['skill_id']}")
                    print(f"    Source: {skill['source']}")
                    print(f"    Latest Version: {skill['latest_version']}")
                    print()

        elif args.command == "get":
            skill = get_skill(client, args.skill_id)
            print(f"Skill Details:")
            print(f"  Title: {skill['display_title']}")
            print(f"  ID: {skill['skill_id']}")
            print(f"  Source: {skill['source']}")
            print(f"  Latest Version: {skill['latest_version']}")
            print(f"  Created: {skill['created_at']}")

        elif args.command == "delete":
            delete_skill(client, args.skill_id, args.force)
            print(f"Skill {args.skill_id} deleted successfully!")

    except anthropic.BadRequestError as e:
        print(f"Bad request error: {e}")
        sys.exit(1)
    except anthropic.AuthenticationError as e:
        print(f"Authentication error: {e}")
        print("Make sure ANTHROPIC_API_KEY is set correctly.")
        sys.exit(1)
    except anthropic.NotFoundError as e:
        print(f"Not found error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
