import random
from app.compare import Compare

# Helper: compare ignoring output order (since you're comparing sets of lines)
def as_set(lst): 
    return set(lst)

def test_compare_exists_and_returns_list():
    cmp = Compare()
    out = cmp.compare([], [])
    assert isinstance(out, list)

def test_identical_lists_different_order_returns_empty():
    data = ["A\n", "B\n", "C\n"]
    shuffled = data.copy()
    random.shuffle(shuffled)
    cmp = Compare()
    assert cmp.compare(data, shuffled) == []  # no differences at all

def test_symmetric_difference_basic():
    db   = ["A\n", "B\n", "C\n"]
    file = ["A\n", "C\n", "D\n"]
    cmp = Compare()
    # B is only in db; D is only in file
    assert as_set(cmp.compare(db, file)) == {"B\n", "D\n"}

def test_case_is_sensitive_by_default():
    db   = ["Rafiki - The Lion King\n"]
    file = ["rafiki - The Lion King\n"]
    cmp = Compare()
    # both lines are unique to their respective lists
    assert as_set(cmp.compare(db, file)) == {
        "Rafiki - The Lion King\n",
        "rafiki - The Lion King\n",
    }

def test_duplicates_do_not_create_duplicate_differences():
    db   = ["Anna - Frozen\n", "Anna - Frozen\n"]          # duplicated in db
    file = []                                               # not present in file
    cmp = Compare()
    # Only one difference value should be reported
    assert cmp.compare(db, file) == ["Anna - Frozen\n"]

def test_duplicates_on_both_sides_cancel_out():
    db   = ["X\n", "X\n", "Y\n"]
    file = ["X\n", "X\n", "Y\n"]
    cmp = Compare()
    assert cmp.compare(db, file) == []
