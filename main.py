import sys
import re


def prompt_for_type(name, type_hint):
    if type_hint == "string":
        return input(f"{name} (string): ")
    elif type_hint == "hex":
        while True:
            val = input(f"{name} (hex, e.g., #ffffff): ")
            if re.fullmatch(r"#?[0-9a-fA-F]{6}", val):
                return val if val.startswith("#") else "#" + val
            print("Invalid hex color.")
    elif type_hint.startswith("range"):
        match = re.match(r"range (\d+(?:\.\d+)?)\.\.(\d+(?:\.\d+)?)", type_hint)
        if not match:
            raise ValueError(f"Invalid range: {type_hint}")
        low, high = float(match.group(1)), float(match.group(2))
        while True:
            val = input(f"{name} (range {low}..{high}): ")
            try:
                fval = float(val)
                if low <= fval <= high:
                    return str(fval)
            except ValueError:
                pass
            print("Out of range or invalid number.")


def parse_tform(filename):
    fields = []
    with open(filename) as f:
        for line in f:
            if "=" in line:
                key, val = map(str.strip, line.split("=", 1))
                fields.append((key, val))
    return fields


def main(tform_path, out_path):
    fields = parse_tform(tform_path)
    results = {}
    for key, type_hint in fields:
        results[key] = prompt_for_type(key, type_hint)

    with open(out_path, "w") as f:
        for k, v in results.items():
            f.write(f"{k} = {v}\n")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: tform <schema.tform> <output.conf>")
        sys.exit(1)
    main(sys.argv[1], sys.argv[2])
