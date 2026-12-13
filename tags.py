def normalize_tag(text):
    tag = text.strip()
    if tag == "":
        raise ValueError("Tag is empty")
    tag = tag.lower()
    return tag
