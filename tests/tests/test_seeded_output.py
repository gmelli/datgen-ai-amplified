"""
Seeded output must stay the same between versions.

Written by hand, not generated from test_manifest.yaml.
"""

from datgen import DatGenClassic


def test_seeded_categorical_output_is_unchanged():
    """These rows were produced by the first release (one draw per cell)."""
    df = DatGenClassic(
        n_samples=3, n_features=4, n_classes=2, random_state=42
    ).generate()

    assert df.values.tolist() == [
        ["g", "d", "h", "e", "c1"],
        ["g", "j", "c", "g", "c0"],
        ["h", "e", "d", "h", "c1"],
    ]
