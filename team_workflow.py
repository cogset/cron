#!/usr/bin/env python3
"""
Team workflow script: creates a team, messages all members, then deletes the team.
"""

import json
import os
import sys
from datetime import datetime


DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "teams.json")


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"teams": {}, "messages": []}


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


def create_team(name, members):
    data = load_data()
    if name in data["teams"]:
        print(f"Error: Team '{name}' already exists.")
        return False
    data["teams"][name] = {"members": members, "created_at": datetime.now().isoformat()}
    save_data(data)
    print(f"Created team '{name}' with members: {', '.join(members)}")
    return True


def send_message_to_team(team_name, message):
    data = load_data()
    if team_name not in data["teams"]:
        print(f"Error: Team '{team_name}' not found.")
        return False
    members = data["teams"][team_name]["members"]
    timestamp = datetime.now().isoformat()
    for member in members:
        entry = {"to": member, "team": team_name, "message": message, "sent_at": timestamp}
        data["messages"].append(entry)
        print(f"  Sent to {member}: {message}")
    save_data(data)
    print(f"Message sent to all {len(members)} member(s) of '{team_name}'.")
    return True


def delete_team(name):
    data = load_data()
    if name not in data["teams"]:
        print(f"Error: Team '{name}' not found.")
        return False
    del data["teams"][name]
    save_data(data)
    print(f"Deleted team '{name}'.")
    return True


def main():
    team_name = "test-team"
    members = ["alice", "bob", "charlie"]

    print("=== Team Workflow ===\n")

    # Step 1: Create team
    print("Step 1: Creating team...")
    if not create_team(team_name, members):
        sys.exit(1)

    # Step 2: Send message to all members
    print("\nStep 2: Sending message to all members...")
    if not send_message_to_team(team_name, "hello"):
        sys.exit(1)

    # Step 3: Delete team
    print("\nStep 3: Deleting team...")
    if not delete_team(team_name):
        sys.exit(1)

    # Clean up data file
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)

    print("\n=== Workflow complete ===")


if __name__ == "__main__":
    main()
