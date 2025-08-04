def parse(response: dict) -> list[str]:
    return [
        person.get("login")
        for person in response.get("people", {}).get("result", [])
        if "login" in person
    ]
