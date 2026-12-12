import tomllib
from pathlib import Path

EXAMPLE = Path(__file__).parents[3] / "deploy/secrets.example.toml"
DEVICES = ["N1", "N2", "N3", "N4", "N5", "N6", "REF", "INJ"]


def test_example_parses_and_lists_every_device() -> None:
    data = tomllib.loads(EXAMPLE.read_text())
    assert set(data["devices"]) == set(DEVICES)
    for name in DEVICES:
        device = data["devices"][name]
        assert {"node_id", "mac_key", "command_key", "mqtt_password"} <= device.keys()


def test_example_holds_only_placeholders() -> None:
    data = tomllib.loads(EXAMPLE.read_text())
    secrets = [data["wifi"]["password"], data["mqtt"]["hub_password"]]
    secrets += [d["mac_key"] for d in data["devices"].values()]
    secrets += [d["command_key"] for d in data["devices"].values()]
    secrets += [d["mqtt_password"] for d in data["devices"].values()]
    assert all(s.startswith("CHANGE_ME") for s in secrets)


def test_no_key_is_shared_across_the_fleet() -> None:
    data = tomllib.loads(EXAMPLE.read_text())
    assert "command_key" not in data.get("hub", {})
