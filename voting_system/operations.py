from models import Voter, Candidate

voters = {}
candidates = {}


# CREATE
def register_voter():
    voter_id = input("Enter voter ID: ")
    name = input("Enter voter name: ")

    if voter_id in voters:
        print("Voter already exists.")
        return

    voters[voter_id] = Voter(voter_id, name)
    print("Voter registered successfully.")


def add_candidate():
    candidate_id = input("Enter candidate ID: ")
    name = input("Enter candidate name: ")

    if candidate_id in candidates:
        print("Candidate already exists.")
        return

    candidates[candidate_id] = Candidate(candidate_id, name)
    print("Candidate added successfully.")


# READ
def view_voters():
    if not voters:
        print("No voters found.")
        return

    for v in voters.values():
        print(v.voter_id, v.name, v.has_voted)


def view_candidates():
    if not candidates:
        print("No candidates found.")
        return

    for c in candidates.values():
        print(c.candidate_id, c.name, c.votes)


# UPDATE
def update_voter():
    voter_id = input("Enter voter ID: ")

    if voter_id not in voters:
        print("Voter not found.")
        return

    new_name = input("Enter new name: ")
    voters[voter_id].name = new_name
    print("Voter updated.")


def update_candidate():
    candidate_id = input("Enter candidate ID: ")

    if candidate_id not in candidates:
        print("Candidate not found.")
        return

    new_name = input("Enter new name: ")
    candidates[candidate_id].name = new_name
    print("Candidate updated.")


# DELETE
def delete_voter():
    voter_id = input("Enter voter ID: ")

    if voter_id in voters:
        del voters[voter_id]
        print("Voter deleted.")
    else:
        print("Voter not found.")


def delete_candidate():
    candidate_id = input("Enter candidate ID: ")

    if candidate_id in candidates:
        del candidates[candidate_id]
        print("Candidate deleted.")
    else:
        print("Candidate not found.")
        
def cast_vote():
    voter_id = input("Enter voter ID: ")
    candidate_id = input("Enter candidate ID: ")

    if voter_id not in voters:
        print("Invalid voter.")
        return

    if candidate_id not in candidates:
        print("Invalid candidate.")
        return

    voter = voters[voter_id]

    if voter.has_voted:
        print("Voter has already voted.")
        return

    candidates[candidate_id].votes += 1
    voter.has_voted = True

    print("Vote cast successfully.")


def view_results():
    if not candidates:
        print("No candidates.")
        return

    for c in candidates.values():
        print(c.name, ":", c.votes)

    winner = max(candidates.values(), key=lambda x: x.votes)
    print("Winner:", winner.name)