from importlib.metadata import version


def test_package_import():
    import pigeon_research

    assert pigeon_research.__name__ == "pigeon_research"


def test_package_version():
    assert version("pigeon-research") == "0.1.0"
