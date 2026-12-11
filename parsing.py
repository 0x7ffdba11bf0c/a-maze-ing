def read_config(path: str) -> dict[str, str]:
    config: dict[str, str] = {}
    with open(path, "r", encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                raise ValueError(f"line {number}: expected KEY=VALUE")
            key, value = line.split("=", 1)
            key = key.strip()
            if key in config:
                raise ValueError(f"line {number}: duplicate key {key}")
            config[key] = value.strip()
    return config


def parse_coords(value: str) -> tuple[int, int]:
    parts = value.split(",")
    if len(parts) != 2:
        raise ValueError(f"invalid coordinates: {value!r} (expected x,y)")
    return int(parts[0]), int(parts[1])


def parse_bool(value: str) -> bool:
    if value.capitalize() not in ("True", "False"):
        raise ValueError(f"expected True or False, got {value!r}")
    return value.capitalize() == "True"
