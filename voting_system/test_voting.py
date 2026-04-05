from models import Voter, Candidate


def test_voter_creation():
    v = Voter("V1", "John")
    assert v.name == "John"
    assert v.has_voted is False


def test_candidate_votes():
    c = Candidate("C1", "Alice")
    c.votes += 1
    assert c.votes == 1


def test_voter_votes_once():
    v = Voter("V1", "John")
    v.has_voted = True
    assert v.has_voted is True