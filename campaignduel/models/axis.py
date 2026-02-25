"""
Individual axis to judge electorate/policies.
"""

from __future__ import annotations

from enum import StrEnum


class Axis(StrEnum):
    """
    Interpretable axis for electorate model.

    Convention:
        - Negative = More left leaning
        - Positive = More right leaning
        (in modern American context)
    """

    SOCIAL = "social"
    FISCAL = "fiscal"

    @classmethod
    def ordered_default(cls) -> list["Axis"]:
        """
        Return canonical ordering for vector consistency.

        Returns
        -------
        list[Axis]
            List of axes ordered for vector consistency.
        """
        return [
            cls.SOCIAL,
            cls.FISCAL, 
        ]
