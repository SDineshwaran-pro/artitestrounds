"""
questions.py — Central aggregator for the whole interview question dataset.

Combines:
  - questions_dataeng.py           (Experienced -> Data Engineer)
  - questions_experienced_tracks.py (Experienced -> Web Dev, SQL Dev, Full Stack,
                                      Networking, Support, CRM Dev, Angular, Node,
                                      Next.js, JavaScript, PHP)
  - generators_fresher.py           (Fresher -> Java, C, Python)
  - questions_hr.py                 (HR round, any level)

This is the single import point the app and scorer use.
"""

import random

from questions_dataeng import QUESTION_BANK as _DATAENG_QUESTIONS
from questions_experienced_tracks import TRACKS as _EXPERIENCED_TRACKS
from generators_fresher import get_fresher_language_pool
from questions_hr import HR_BANK

LEVELS = ["Fresher", "Experienced"]

FRESHER_LANGUAGES = ["Java", "C", "Python"]

EXPERIENCED_TRACKS = ["Data Engineer"] + sorted(_EXPERIENCED_TRACKS.keys())

# Cache generated fresher pools (generation is deterministic/seeded, cheap to rebuild,
# but no need to regenerate every call)
_FRESHER_CACHE = {}


def _get_experienced_pool(track: str):
    if track == "Data Engineer":
        return list(_DATAENG_QUESTIONS)
    return list(_EXPERIENCED_TRACKS.get(track, []))


def _get_fresher_pool(language: str):
    if language not in _FRESHER_CACHE:
        _FRESHER_CACHE[language] = get_fresher_language_pool(language)
    return list(_FRESHER_CACHE[language])


def get_technical_pool(level: str, track_or_language: str):
    """Returns the full technical question pool for a given level + track/language."""
    if level == "Fresher":
        return _get_fresher_pool(track_or_language)
    return _get_experienced_pool(track_or_language)


def build_interview_queue(level: str, track_or_language: str, n_technical: int, n_hr: int):
    """Samples n_technical questions from the chosen pool + n_hr HR questions,
    HR questions appended at the end as the 'HR Round'."""
    pool = get_technical_pool(level, track_or_language)
    random.shuffle(pool)
    technical = pool[:n_technical]

    hr_pool = list(HR_BANK)
    random.shuffle(hr_pool)
    hr = hr_pool[:n_hr]

    return technical + hr


def all_questions_for_training():
    """Every question across the whole dataset — used once at startup to fit
    the local TF-IDF vectorizer in scorer.py."""
    all_q = list(_DATAENG_QUESTIONS) + list(HR_BANK)
    for track_qs in _EXPERIENCED_TRACKS.values():
        all_q.extend(track_qs)
    for lang in FRESHER_LANGUAGES:
        all_q.extend(_get_fresher_pool(lang))
    return all_q


def pool_size(level: str, track_or_language: str):
    return len(get_technical_pool(level, track_or_language))
