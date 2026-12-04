"""Model adından model ailesini çıkarır: 'Model Y Premium RWD' -> 'Model Y', 'MG4 Electric 64 kWh' -> 'MG4'."""
JOIN_FIRST = {"Model", "ID.", "IONIQ", "ATTO", "VF", "MIFA", "ORA", "Deepal", "DS", "Proace", "Mustang",
              "AMG", "Range", "Air", "Funky", "E-Scudo", "e", "N°", "Grand", "Gravity"}
JOIN_SECOND = {"SUV", "SURF", "Rover", "Mach-E", "Buzz", "Cat", "VITARA"}
NOT_SECOND = {"kWh", "AWD", "RWD", "FWD", "Long", "Standard", "Pro", "Pure", "Performance", "Advance", "Plus"}


def aile(brand, model):
    f = _aile(brand, model)
    if brand == "Opel" and f.endswith("-e") and f != "Ampera-e":
        f = f[:-2]                                   # Corsa-e -> Corsa
    if brand == "Kia" and f in ("e-Niro", "e-Soul"):
        f = f[2:]
    if brand == "Renault" and f in ("Kangoo E-Tech", "Twingo E-Tech"):
        f = f.split()[0]
    if brand in ("Audi", "Polestar") and f.endswith(" SUV"):
        f = f[:-4]
    return f


def _aile(brand, model):
    if brand == "Audi" and "e-tron GT" in model:
        return "e-tron GT"
    if brand == "Smart" and model.lower().startswith(("eq fortwo", "fortwo")):
        return "ForTwo"
    if brand == "Smart" and model.lower().startswith(("eq forfour", "forfour")):
        return "ForFour"
    if brand == "Mitsubishi" and model.startswith("Eclipse Cross"):
        return "Eclipse Cross"
    t = model.split()
    if len(t) == 1:
        return t[0]
    first, second = t[0], t[1]
    join = (first in JOIN_FIRST or second in JOIN_SECOND) and second not in NOT_SECOND and not second[0].isdigit() or \
           (first in {"Model", "IONIQ", "ATTO", "VF", "MIFA", "ORA", "Deepal", "DS", "N°"} and second[0].isdigit() and "kWh" not in second)
    if second == "E-Tech" and first.isdigit():      # Renault 4 / 5 E-Tech
        join = True
    if first in ("Air", "Gravity"):          # Lucid: Air Grand Touring -> Air
        join = False
    if first == "Range" and len(t) > 2 and t[2] == "Sport":
        return " ".join(t[:3])
    if first == "e" and second != "VITARA":   # Honda e
        join = False
    return f"{first} {second}" if join else first
