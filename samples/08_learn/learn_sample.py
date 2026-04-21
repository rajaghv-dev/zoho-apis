"""
Zoho Learn API — comprehensive sample
Scopes needed:
  ZohoLearn.course.ALL
  ZohoLearn.lesson.ALL
  ZohoLearn.attachment.ALL
  ZohoLearn.discussion.READ
  ZohoLearn.questionbank.ALL
  ZohoLearn.customportal.ALL
  ZohoLearn.customportaluser.ALL
  ZohoLearn.network.READ
  ZohoLearn.hubMember.CREATE
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from dotenv import load_dotenv
from zoho_auth import get_session

load_dotenv()

LEARN_BASE = "https://learn.zoho.com/learn/api/v1"


# ── Hubs (portals) ────────────────────────────────────────────────────────────

def list_hubs(s):
    """List all Learn portals (hubs) the user belongs to."""
    r = s.get(f"{LEARN_BASE}/hubs")
    r.raise_for_status()
    return r.json().get("scopes", [])


# ── Courses ───────────────────────────────────────────────────────────────────

def list_courses(s, portal_url, page=0, limit=20):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/course",
              params={"pageIndex": page, "limit": limit})
    r.raise_for_status()
    return r.json().get("COURSE", [])


def get_course(s, portal_url, course_url):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/course",
              params={"course.url": course_url})
    r.raise_for_status()
    return r.json().get("COURSE", {})


def get_course_rating(s, portal_url, course_id):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/rating")
    r.raise_for_status()
    return r.json()


def get_course_resources(s, portal_url, course_id):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/file")
    r.raise_for_status()
    return r.json().get("ATTACHMENTS", [])


def get_course_status(s, portal_url, course_id, member_view=True):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/status",
              params={"isMemberView": str(member_view).lower()})
    r.raise_for_status()
    return r.json()


def enroll_in_course(s, portal_url, course_id):
    r = s.post(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/enroll")
    r.raise_for_status()
    return r.json()


def complete_course(s, portal_url, course_id):
    r = s.post(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/complete")
    r.raise_for_status()
    return r.json()


# ── Course Members ────────────────────────────────────────────────────────────

def get_course_members(s, portal_url, course_id):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/member")
    r.raise_for_status()
    return r.json().get("MEMBERS", {})


def add_course_member(s, portal_url, course_id, user_ids, role="MEMBER"):
    r = s.post(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/member",
               json={"userIds": user_ids if isinstance(user_ids, list) else [user_ids],
                     "role": role})
    r.raise_for_status()
    return r.json()


def change_member_role(s, portal_url, course_id, user_id, role):
    r = s.put(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/member/{user_id}",
              json={"role": role})
    r.raise_for_status()
    return r.json()


# ── Lessons ───────────────────────────────────────────────────────────────────

def get_lesson(s, portal_url, course_url, lesson_url):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/course//lesson/",
              params={"course.url": course_url, "lesson.url": lesson_url})
    r.raise_for_status()
    return r.json().get("LESSON", {})


def create_lesson(s, portal_url, course_id, name, lesson_type="TEXT"):
    """
    lesson_type: TEXT | DOCUMENT | VIDEO | IMAGE | BLOCK | QUIZ | CHAPTER | ASSIGNMENT
    """
    r = s.post(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/lesson",
               json={"name": name, "type": lesson_type})
    r.raise_for_status()
    return r.json().get("LESSON", {})


def complete_lesson(s, portal_url, course_id, lesson_id):
    r = s.post(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/lesson/{lesson_id}/complete")
    r.raise_for_status()
    return r.json()


def get_lesson_discussions(s, portal_url, course_id, lesson_id):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/course/{course_id}/lesson/{lesson_id}/discussion")
    r.raise_for_status()
    return r.json().get("DISCUSSIONS", [])


# ── Question Banks ────────────────────────────────────────────────────────────

def create_question_bank(s, portal_url, name, description="", is_public=False):
    r = s.post(f"{LEARN_BASE}/portal/{portal_url}/question-bank",
               json={"name": name, "description": description, "isPublic": is_public})
    r.raise_for_status()
    return r.json().get("QUESTION_BANK", {})


def get_question_bank(s, portal_url, qb_url):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/question-bank",
              params={"questionbank.url": qb_url})
    r.raise_for_status()
    return r.json().get("QUESTION_BANK", {})


def list_question_banks(s, portal_url):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/question-bank")
    r.raise_for_status()
    return r.json().get("QUESTION_BANKS", [])


# ── Custom Portals ────────────────────────────────────────────────────────────

def list_custom_portals(s, portal_url):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/customportal")
    r.raise_for_status()
    return r.json().get("CUSTOM_PORTALS", [])


def invite_custom_portal_users(s, portal_url, custom_portal_id, userlist):
    """
    userlist: [{"emailId": "x@y.com", "fname": "First", "lname": "Last"}, ...]
    """
    r = s.post(f"{LEARN_BASE}/portal/{portal_url}/invite",
               json={"customPortalId": custom_portal_id, "userlist": userlist})
    r.raise_for_status()
    return r.json()


def get_pending_invites(s, portal_url, custom_portal_id):
    r = s.get(f"{LEARN_BASE}/portal/{portal_url}/customportal/{custom_portal_id}/invites")
    r.raise_for_status()
    return r.json().get("clients", [])


def enable_custom_portal(s, portal_url, custom_portal_id):
    r = s.post(f"{LEARN_BASE}/portal/{portal_url}/customportal/{custom_portal_id}/enable")
    r.raise_for_status()
    return r.json()


def activate_custom_portal_user(s, portal_url, custom_portal_id, user_id):
    r = s.post(f"{LEARN_BASE}/portal/{portal_url}/customportal/{custom_portal_id}/user/{user_id}/activate")
    r.raise_for_status()
    return r.json()


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    s = get_session()

    # 1. List hubs
    print("\n── 1. Hubs (portals) ───────────────────────────────────────────")
    hubs = list_hubs(s)
    if not hubs:
        print("  No hubs found."); return
    for h in hubs:
        print(f"  [{h.get('id')}] {h.get('name'):30s}  URL: {h.get('url')}")

    portal_url = hubs[0].get("url")
    print(f"\n  Using portal: {portal_url}")

    # 2. List courses
    print("\n── 2. Courses ──────────────────────────────────────────────────")
    courses = list_courses(s, portal_url)
    for c in courses[:4]:
        print(f"  [{c.get('id')}] {c.get('name'):40s}  Status: {c.get('status')}")

    # 3. Get course detail (first available)
    if courses:
        print("\n── 3. Course detail ────────────────────────────────────────────")
        try:
            course_url = courses[0].get("url") or courses[0].get("courseUrl")
            detail = get_course(s, portal_url, course_url)
            print(f"  Name: {detail.get('name')}")
            print(f"  Lessons: {detail.get('lessonCount','?')}  Enrolled: {detail.get('enrollCount','?')}")
        except Exception as e:
            print(f"  {e}")

    # 4. Enroll in a course
    if courses:
        print("\n── 4. Enroll in course ─────────────────────────────────────────")
        course_id = courses[0].get("id")
        try:
            enroll = enroll_in_course(s, portal_url, course_id)
            print(f"  Enroll result: {enroll.get('STATUS','OK')}")
        except Exception as e:
            print(f"  {e}")

        # 5. Course status / report
        print("\n── 5. Course status report ─────────────────────────────────────")
        try:
            status_report = get_course_status(s, portal_url, course_id, member_view=True)
            print(f"  Status data keys: {list(status_report.keys())}")
        except Exception as e:
            print(f"  {e}")

        # 6. Course rating
        print("\n── 6. Course rating ────────────────────────────────────────────")
        try:
            rating = get_course_rating(s, portal_url, course_id)
            overall = rating.get("OVERALLRATING", {})
            print(f"  Average: {overall.get('avgRating','?')} / 5  ({overall.get('ratingCount','?')} ratings)")
        except Exception as e:
            print(f"  {e}")

        # 7. Course resources
        print("\n── 7. Course resources ─────────────────────────────────────────")
        try:
            resources = get_course_resources(s, portal_url, course_id)
            print(f"  {len(resources)} resource(s)")
            for res in resources[:2]:
                print(f"  {res.get('name','?')[:50]}  .{res.get('extension','?')}")
        except Exception as e:
            print(f"  {e}")

        # 8. Course members
        print("\n── 8. Course members ───────────────────────────────────────────")
        try:
            members = get_course_members(s, portal_url, course_id)
            user_details = members.get("usersDetails", [])
            print(f"  {len(user_details)} member(s)")
            for u in user_details[:3]:
                print(f"  {u.get('name','?'):30s}  Role: {u.get('role','?')}  Progress: {u.get('progress','?')}%")
        except Exception as e:
            print(f"  {e}")

        # 9. Create lesson
        print("\n── 9. Create lesson ────────────────────────────────────────────")
        try:
            lesson = create_lesson(s, portal_url, course_id, "Intro to Zoho APIs", "TEXT")
            lesson_id = lesson.get("id")
            print(f"  Lesson: {lesson.get('name')}  ID: {lesson_id}  Type: {lesson.get('type')}")
        except Exception as e:
            print(f"  {e}")
            lesson_id = None

        # 10. Complete lesson
        if lesson_id:
            print("\n── 10. Complete lesson ─────────────────────────────────────────")
            try:
                result = complete_lesson(s, portal_url, course_id, lesson_id)
                print(f"  Result: {result.get('STATUS', result)}")
            except Exception as e:
                print(f"  {e}")

        # 11. Lesson discussions
        if lesson_id:
            print("\n── 11. Lesson discussions ──────────────────────────────────────")
            try:
                discussions = get_lesson_discussions(s, portal_url, course_id, lesson_id)
                print(f"  {len(discussions)} discussion(s)")
                for d in discussions[:2]:
                    print(f"  {d.get('title','')[:60]}")
            except Exception as e:
                print(f"  {e}")

    # 12. Question banks
    print("\n── 12. Create question bank ────────────────────────────────────")
    try:
        qb = create_question_bank(s, portal_url, "API Knowledge Check",
                                  description="Questions for API tutorial module",
                                  is_public=False)
        qb_url = qb.get("url")
        print(f"  Created: {qb.get('name')}  URL: {qb_url}")
    except Exception as e:
        print(f"  {e}")
        qb_url = None

    if qb_url:
        print("\n── 13. Get question bank ───────────────────────────────────────")
        try:
            bank = get_question_bank(s, portal_url, qb_url)
            print(f"  Name: {bank.get('name')}  Questions: {bank.get('questionCount','0')}")
        except Exception as e:
            print(f"  {e}")

    # 14. List question banks
    print("\n── 14. List question banks ─────────────────────────────────────")
    try:
        banks = list_question_banks(s, portal_url)
        print(f"  {len(banks)} question bank(s)")
        for b in banks[:3]:
            print(f"  {b.get('name','')}")
    except Exception as e:
        print(f"  {e}")

    # 15. Custom portals
    print("\n── 15. Custom portals ──────────────────────────────────────────")
    try:
        cps = list_custom_portals(s, portal_url)
        print(f"  {len(cps)} custom portal(s)")
        for cp in cps[:2]:
            print(f"  [{cp.get('id')}] {cp.get('name','')}")
    except Exception as e:
        print(f"  {e}")

    # 16. Complete course (informational)
    if courses:
        print("\n── 16. Complete course (informational) ─────────────────────────")
        course_id = courses[0].get("id")
        try:
            result = complete_course(s, portal_url, course_id)
            print(f"  Result: {result.get('STATUS', result)}")
        except Exception as e:
            print(f"  {e} (expected if already completed or prerequisites not met)")

    print("\n  Done — Learn sample complete.")


if __name__ == "__main__":
    main()
