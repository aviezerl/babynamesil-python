"""Tests for babynamesil data package."""

import pandas as pd

import babynamesil


class TestLoadData:
    """Tests for the main dataset."""

    def test_returns_dataframe(self):
        df = babynamesil.load_data()
        assert isinstance(df, pd.DataFrame)

    def test_has_correct_columns(self):
        df = babynamesil.load_data()
        expected_columns = {"sector", "year", "sex", "name", "n", "prop"}
        assert set(df.columns) == expected_columns

    def test_has_expected_row_count(self):
        df = babynamesil.load_data()
        assert len(df) > 100_000

    def test_year_range(self):
        df = babynamesil.load_data()
        assert df["year"].min() == 1949
        assert df["year"].max() == 2024

    def test_sectors(self):
        df = babynamesil.load_data()
        expected_sectors = {"Jewish", "Muslim", "Christian-Arab", "Druze"}
        assert set(df["sector"].unique()) == expected_sectors

    def test_sex_values(self):
        df = babynamesil.load_data()
        assert set(df["sex"].unique()) == {"M", "F"}

    def test_proportions_valid(self):
        df = babynamesil.load_data()
        assert df["prop"].min() >= 0
        assert df["prop"].max() <= 1

    def test_proportions_sum_to_one(self):
        df = babynamesil.load_data()
        prop_sums = df.groupby(["sector", "year", "sex"])["prop"].sum()
        # Allow small floating point error
        assert all(abs(prop_sums - 1.0) < 0.01)

    def test_counts_are_positive(self):
        df = babynamesil.load_data()
        assert df["n"].min() >= 1


class TestLoadTotals:
    """Tests for the totals dataset."""

    def test_returns_dataframe(self):
        df = babynamesil.load_totals()
        assert isinstance(df, pd.DataFrame)

    def test_has_correct_columns(self):
        df = babynamesil.load_totals()
        expected_columns = {"sector", "sex", "name", "total"}
        assert set(df.columns) == expected_columns

    def test_sectors_match_main_data(self):
        df = babynamesil.load_totals()
        expected_sectors = {"Jewish", "Muslim", "Christian-Arab", "Druze"}
        assert set(df["sector"].unique()) == expected_sectors

    def test_totals_are_positive(self):
        df = babynamesil.load_totals()
        assert df["total"].min() >= 1


class TestLoad1948:
    """Tests for the legacy 1948 dataset."""

    def test_returns_dataframe(self):
        df = babynamesil.load_1948()
        assert isinstance(df, pd.DataFrame)

    def test_only_1948(self):
        df = babynamesil.load_1948()
        assert df["year"].unique().tolist() == [1948]

    def test_uses_christian_not_christian_arab(self):
        df = babynamesil.load_1948()
        assert "Christian" in df["sector"].unique()
        assert "Christian-Arab" not in df["sector"].unique()


class TestLoadOther:
    """Tests for the archived 'Other' sector dataset."""

    def test_returns_dataframe(self):
        df = babynamesil.load_other()
        assert isinstance(df, pd.DataFrame)

    def test_only_other_sector(self):
        df = babynamesil.load_other()
        assert df["sector"].unique().tolist() == ["Other"]

    def test_year_range(self):
        df = babynamesil.load_other()
        assert df["year"].min() == 1985
        assert df["year"].max() == 2021


class TestVersion:
    """Tests for package metadata."""

    def test_version_exists(self):
        assert hasattr(babynamesil, "__version__")
        assert isinstance(babynamesil.__version__, str)

    def test_version_format(self):
        version = babynamesil.__version__
        parts = version.split(".")
        assert len(parts) >= 2
        assert all(part.isdigit() for part in parts[:2])
