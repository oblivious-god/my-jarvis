import re, pathlib, sys
p = pathlib.Path(sys.argv[1])
text = p.read_text() if p.exists() else ""
def setkey(text, section, key, value):
    lines = text.splitlines()
    head = f"[{section}]"
    start = next((i for i, l in enumerate(lines) if l.split("#")[0].strip() == head), None)
    if start is None:
        return "\n".join(lines + ["", head, f"{key} = {value}"]) + "\n"
    end = next((i for i in range(start + 1, len(lines)) if lines[i].lstrip().startswith("[")), len(lines))
    for i in range(start + 1, end):
        if re.match(rf"\s*{key}\s*=", lines[i]):
            lines[i] = f"{key} = {value}"
            break
    else:
        lines.insert(start + 1, f"{key} = {value}")
    return "\n".join(lines) + "\n"
for s, k, v in [
    ("speech", "tts_backend", '"kokoro"'),
    ("speech", "voice_id", '"bm_george"'),
    ("speech", "compute_type", '"int8"'),
    ("memory", "enabled", "true"),
    ("analytics", "enabled", "false"),
    ("agent", "default_system_prompt", '"You are Nuru, a personal assistant. Be concise and honest."'),
]:
    text = setkey(text, s, k, v)
p.write_text(text)
