"""The Azure target's settings, names and definitions (azure.yml, docs/azure.md)."""

import images
import pytest


def test_the_settings_file_as_committed_is_valid():
    settings = images.azure_settings()
    assert settings["gallery_sharing"] == "Private"
    assert settings["security_type"] == "TrustedLaunch"
    assert set(settings) == set(images.AZURE_SETTINGS)


def test_an_environment_variable_overrides_a_setting(monkeypatch):
    monkeypatch.setenv("AZURE_IMAGES_LOCATION", "westeurope")
    monkeypatch.setenv("AZURE_IMAGES_OS_DISK_SIZE_GB", "128")
    settings = images.azure_settings()
    assert settings["location"] == "westeurope"
    assert settings["os_disk_size_gb"] == 128


@pytest.mark.parametrize(
    ("setting", "value", "message"),
    [
        ("NAME_PREFIX", "my-prefix", "name_prefix must be 1 to 10 lower-case letters and digits"),
        ("LOCATION_SHORT", "UKS", "location_short must be 1 to 6 lower-case letters and digits"),
        ("GALLERY_SHARING", "Community", "gallery_sharing must be Private"),
        ("SECURITY_TYPE", "Standard", "security_type must be TrustedLaunch"),
    ],
)
def test_a_bad_setting_is_refused(monkeypatch, setting, value, message):
    monkeypatch.setenv(f"AZURE_IMAGES_{setting}", value)
    with pytest.raises(images.Failure, match=message):
        images.azure_settings()


def test_names_come_from_the_settings_and_the_run():
    names = images.azure_names("2611291530")
    assert names == {"resource_group_name": "rg-ldo-uks-images-2611291530", "gallery_name": "galldouksimages2611291530"}


def test_a_run_id_with_hyphens_is_refused():
    """Gallery names allow no hyphens, and the run id is in the gallery's name."""
    with pytest.raises(images.Failure, match="run id must be"):
        images.azure_names("run-1")


def test_an_image_definition_is_identified_by_publisher_image_and_profile():
    definition = images.azure_definition(images.Image.load("ubuntu-24.04"))
    assert definition["os_type"] == "Linux"
    assert definition["identifier"] == {"publisher": "libre-devops", "offer": "ubuntu-24.04", "sku": "level1-server"}


def test_a_role_image_takes_its_profile_from_its_base():
    definition = images.azure_definition(images.Image.load("azdo-agent-rhel-9"))
    assert definition["identifier"]["offer"] == "azdo-agent-rhel-9"
    assert definition["identifier"]["sku"] == images.load_profile(images.Image.load("rhel-9"), images.AZURE_TARGET).tag


@pytest.mark.parametrize("name", ["ubuntu-24.04", "rhel-9", "azdo-agent-ubuntu-24.04", "gitlab-runner-rhel-9"])
def test_images_have_both_targets(name):
    assert images.Image.load(name).targets() == ["azure-arm", "qemu"]


def test_the_golden_images_pin_their_marketplace_base():
    for name in ("ubuntu-24.04", "rhel-9"):
        base = images.Image.load(name).spec["azure"]["base"]
        assert set(base) == {"publisher", "offer", "sku", "version"}
        assert base["version"].lower() != "latest"
