"""Find -> fix regression tests for the UiS Vulnerable Student App (Chapter 14).

Every headline fix becomes a *paired* test: the attack is blocked AND the
feature still works, so the bug can never silently return. These tests PASS
only after the Chapter 14 fixes are applied; against the still-vulnerable app
they fail (which is the point — run them before and after).

Seed data (db/seed.sql): Alice is user id 4, her grade is /grades/1;
Charlie is user id 6, his grade is /grades/3; Bob is user id 5.

Run on the Docker host:
    pytest tests/test_security_regressions.py -v
"""
import os
import requests

# CI runs on the Docker host, so localhost is correct. Running the suite by hand from a
# separate Kali VM? Set TARGET to the app's LAN address (e.g. http://172.16.130.1:18181),
# the same substitution Chapter 8 makes for every URL in Part III.
BASE = os.getenv("TARGET", "http://localhost:18181")


def login(email, password):
    s = requests.Session()
    s.post(f"{BASE}/login", data={"email": email, "password": password})
    return s


def test_sqli_quote_no_longer_500s():                 # V08 attack blocked
    alice = login("alice@student.dat250.local", "Alice123")
    assert alice.get(f"{BASE}/courses/search", params={"q": "'"}).status_code == 200


def test_course_search_still_works():                 # feature intact
    alice = login("alice@student.dat250.local", "Alice123")
    r = alice.get(f"{BASE}/courses/search", params={"q": "security"})
    assert "Software Security" in r.text


def test_idor_grade_blocked():                        # V04 attack blocked
    alice = login("alice@student.dat250.local", "Alice123")
    assert alice.get(f"{BASE}/grades/3").status_code == 403   # Charlie's grade


def test_owner_reads_own_grade():                     # feature intact
    alice = login("alice@student.dat250.local", "Alice123")
    assert alice.get(f"{BASE}/grades/1").status_code == 200   # Alice's own


def test_authz_student_cannot_change_role():          # V11 attack blocked
    alice = login("alice@student.dat250.local", "Alice123")
    r = alice.post(f"{BASE}/admin/users/5/role", data={"role": "admin"})
    assert r.status_code == 403


def test_xss_bio_escaped():                           # V05 attack blocked
    alice = login("alice@student.dat250.local", "Alice123")
    alice.post(f"{BASE}/profile/update", data={"bio": "<script>alert(1)</script>"})
    assert "<script>alert(1)" not in alice.get(f"{BASE}/profile/4").text
