"""
Israeli baby names dataset (1949-2024) from CBS.

This package provides access to Israeli baby name statistics from the
Israel Central Bureau of Statistics (CBS). Data includes names given to
at least 5 babies per year, categorized by sector, sex, and year.

Datasets:
    - load_data(): Main dataset with yearly counts (1949-2024)
    - load_totals(): Aggregated totals by name/sector/sex
    - load_1948(): Legacy 1948 data from earlier CBS release
    - load_other(): Archived "Other" sector data (1985-2021)

Example:
    >>> import babynamesil
    >>> df = babynamesil.load_data()
    >>> df.head()
       sector  year sex  name     n      prop
    0  Jewish  1949   F  רחל  1362  0.038065
    1  Jewish  1949   F  אסתר  1344  0.037562
    2  Jewish  1949   F  שרה  1190  0.033258
    3  Jewish  1949   F  מרים   964  0.026942
    4  Jewish  1949   F  חנה   895  0.025013

Data Source:
    CBS Release 391/2025
    https://www.cbs.gov.il/he/mediarelease/DocLib/2025/391/11_25_391t1.xlsx
"""

from importlib.resources import files
from typing import TYPE_CHECKING

import pandas as pd

if TYPE_CHECKING:
    from pandas import DataFrame

__version__ = "0.2.1"
__all__ = ["load_data", "load_totals", "load_1948", "load_other", "__version__"]


def _load_parquet(filename: str) -> "DataFrame":
    """Load a parquet file from the package data directory."""
    data_path = files("babynamesil.data").joinpath(filename)
    return pd.read_parquet(data_path)


def load_data() -> "DataFrame":
    """
    Load the main baby names dataset (1949-2024).

    Returns
    -------
    pandas.DataFrame
        DataFrame with columns:
        - sector : str
            Demographic sector: "Jewish", "Muslim", "Christian-Arab", or "Druze"
        - year : int
            Birth year (1949-2024)
        - sex : str
            "M" for male, "F" for female
        - name : str
            Baby name in Hebrew
        - n : int
            Count of babies given this name in that year
        - prop : float
            Proportion within the year/sector/sex group (0-1)

    Examples
    --------
    >>> import babynamesil
    >>> df = babynamesil.load_data()
    >>> df[df['name'] == 'נועם'].head()

    >>> # Top 5 names in 2024 by sector
    >>> df[df['year'] == 2024].groupby(['sector', 'sex']).apply(
    ...     lambda x: x.nlargest(5, 'n')
    ... )
    """
    return _load_parquet("babynamesIL.parquet")


def load_totals() -> "DataFrame":
    """
    Load aggregated totals by name/sector/sex across all years.

    Returns
    -------
    pandas.DataFrame
        DataFrame with columns:
        - sector : str
            Demographic sector
        - sex : str
            "M" or "F"
        - name : str
            Baby name in Hebrew
        - total : int
            Total count across all years (1949-2024), from CBS source data.
            Includes all registrations, even from years with fewer than 5 babies.

    Examples
    --------
    >>> import babynamesil
    >>> totals = babynamesil.load_totals()
    >>> # Most popular names of all time
    >>> totals.groupby('sex').apply(lambda x: x.nlargest(10, 'total'))
    """
    return _load_parquet("babynamesIL_totals.parquet")


def load_1948() -> "DataFrame":
    """
    Load legacy 1948 data from an earlier CBS release.

    This data is kept separate as the primary dataset now uses
    CBS release 391/2025 which starts from 1949.

    Note
    ----
    This dataset uses "Christian" (not "Christian-Arab") as the sector name,
    matching the terminology from the original data source.

    Returns
    -------
    pandas.DataFrame
        Same structure as load_data(), but only for year 1948.
    """
    return _load_parquet("babynamesIL_1948.parquet")


def load_other() -> "DataFrame":
    """
    Load archived "Other" sector data (1985-2021).

    The "Other" sector included populations not classified as Jewish, Muslim,
    Christian, or Druze. CBS discontinued publishing this sector after 2021.

    Note
    ----
    This dataset is provided for historical reference only.
    The "Other" sector is no longer updated.

    Returns
    -------
    pandas.DataFrame
        Same structure as load_data(), but only for "Other" sector.
    """
    return _load_parquet("babynamesIL_other.parquet")
