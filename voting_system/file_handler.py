import json
from models import Voter, Candidate
from operations import voters, candidates


def save_data():
    data = {
        "voters": {vid: vars(v) for vid, v in voters.items()},
        "candidates": {cid: vars(c) for cid, c in candidates.items()}
    }

    with open("data.json", "w") as f:
        json.dump(data, f)


def load_data():
    try:
        with open("data.json", "r") as f:
            data = json.load(f)

            for vid, v in data["voters"].items():
                voter = Voter(vid, v["name"])
                voter.has_voted = v["has_voted"]
                voters[vid] = voter

            for cid, c in data["candidates"].items():
                candidate = Candidate(cid, c["name"])
                candidate.votes = c["votes"]
                candidates[cid] = candidate

    except FileNotFoundError:
        pass