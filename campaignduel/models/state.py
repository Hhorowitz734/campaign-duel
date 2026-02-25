"""
Model for a US State.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import fsum
from typing import Dict, List, Mapping, Optional

from .axis import Axis
from campaignduel.utils.clamp import _clamp

@dataclass(slots=True)
class State:
    """
    US state represented by electorate vector.
    """

    name: str
    """
    State name.
    """

    population: int
    """
    State population.
    """

    electoral_votes: int
    """
    Number of electoral votes.
    """

    axes: List[Axis]
    """
    Ordered axes on which voters ideology is decided.
    """

    electorate_vec: List[float]
    """
    Vector of electorate views.
    """

    def __post_init__(self) -> None:
        """
        Ensures valid state.
        """
        if not self.name:
            raise ValueError(
                "State name must not be empty."
            )

        if len(self.axes) != len(self.electorate_vec):
            raise ValueError(
                    f"Axes and electoral_vec must have same len for state: {self.name}"
                    )

    @classmethod
    def from_axes_dict(
        cls,
        *,
        name: str,
        population: int,
        electoral_votes: int,
        axes: list[Axes],
        values: Mapping[Axis | float],
        axis_min: float = -1.0,
        axis_max: float = 1.0,
        ) -> "State":
        """
        Construct a State using a mapping of axis values.

        Parameters
        ----------
        name : str
            Name of the state.
        population : int
            Population of the state
        axes : list[Axes]
            Canonically ordered list of axes.
        values : Mapping[Axis | float]
            Mapping from Axis to state attitude value.
        axis_min : float
            Minimum value for axes attitudes.
        axis_max : float
            Maximum value for axes attitudes.

        Returns
        -------
        State
            Representation of US state.
        """
        if axis_min >= axis_max:
            raise ValueError(
                "axis_min must be strictly greater than axis_max"
            )

        missing = [ax for ax in axes if ax not in values]
        if missing:
            raise ValueError(
                f"Missing axis values for state '{name}': "
                + ", ".join(ax.value for ax in missing)
            )

        vec = [
            _clamp(float(values[ax]), axis_min, axis_max)
            for ax in axes
        ]

        return cls(
            name=name,
            electoral_votes=electoral_votes,
            axes=list(axes),
            electorate_vec=vec,
            bias=float(bias),
        )

    def axis_values(self) -> Dict[Axis, float]:
        """
        Return values for attitudes for axes.

        Returns
        -------
        Dict[Axis, float]
            Mapping of Axis to attitude score.
        """
        return {
            ax : float(v) for ax, v in zip(self.axes, self.electorate_vec)
        }

    def dot(
        self,
        candidate_vec: List[float]
    ) -> float:
        """
        Dot product between state and candidate values.
        
        Parameters
        ----------
        candidate_vec : List[float]
            Vector of candidate's values.

        Returns
        -------
        float
            Dot product of candidate and state vecs.
        """
        if len(candidate_vec) != len(self.electorate_vec):
            raise ValueError(
                "candidate_vec must match electorate_vec"
            )
        return fsum(a * b for a,b in zip(self.electorate_vec, candidate_vec))

    def clamp_electorate(
        self,
        *,
        axis_min: float = -1.0,
        axis_max: float = 1.0,
    ) -> None:
        """
        Clamp electorate values between min and max.

        Parameters
        ----------
        axis_min : float
            Minimum value for axes attitudes.
        axis_max : float
            Maximum value for axes attitudes.
        """
        self.electorate_vec = [
            _clamp(
                float(v),
                axis_min,
                axis_max
            ) for v in self.electorate_vec
        ]
