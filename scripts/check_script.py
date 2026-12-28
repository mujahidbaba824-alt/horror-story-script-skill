"""Check a horror narration script.
Usage: check_script.py script.md --minutes 15 --stories 2 [--source source.md] [--wpm 190]"""
import argparse, re, sys

FEAR = re.compile(r"\b(terrif\w*|horrif\w*|horror|scar(?:y|ed|iest)|creep\w*|blood\w*|dead|death|die[ds]?|kill\w*|"
                  r"scream\w*|dark\w*|eerie|sinister|evil|panic\w*|fear|afraid|nightmare|haunt\w*|disturb\w*)\b", re.I)
INTRO = re.compile(r"welcome (back|to)|in (this|today's) video|hey guys|don't forget to|subscribe", re.I)
CLICHE = re.compile(r"little did I know|chills? (ran|went|run) down|blood ran cold|to this day", re.I)
NOTX = re.compile(r"\b(?:wasn't|isn't|not)\b[^.?!]{2,40}[.,] It (?:was|is)\b", re.I)


def words(t):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'-]*", t.replace("’", "'"))


def syllables(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w) if len(w) > 3 else w
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--minutes", type=float, required=True)
    ap.add_argument("--stories", type=int, default=2)
    ap.add_argument("--source")
    ap.add_argument("--wpm", type=float, default=190)
    a = ap.parse_args()
    text = open(a.file, encoding="utf-8-sig").read()
    sec = re.findall(r"(?ms)^##\s*(Story\s*\d+|Closing)[^\n]*\n(.*?)(?=^##\s|\Z)", text)
    stories = [b for h, b in sec if h.lower().startswith("story")]
    closing = " ".join(b for h, b in sec if h.lower() == "closing")
    warn, stats = [], []
    if len(stories) != a.stories:
        warn.append(f"found {len(stories)} stories, need {a.stories}")
    for i, p in enumerate(stories, 1):
        w = words(p)
        if not w:
            warn.append(f"story {i} is empty")
            continue
        s = [x for x in re.split(r"[.?!]+[\"'”’]?\s+", p.strip()) if words(x)]
        n, avg = len(w), len(w) / len(s)
        short = sum(len(words(x)) <= 7 for x in s) / len(s) * 100
        hard = sum(syllables(x) >= 4 for x in w) / n * 100
        fear = [len(FEAR.findall(" ".join(w[k * n // 3:(k + 1) * n // 3]))) / max(1, n / 3) * 1000 for k in range(3)]
        stats.append((n, avg))
        print(f"Story {i}: {n} words, {n / a.wpm:.1f} min | sentence {avg:.1f} | short {short:.0f}% | "
              f"long words {hard:.1f}% | fear per 1000 by third {fear[0]:.0f}/{fear[1]:.0f}/{fear[2]:.0f}")
        if not 9 <= avg <= 21:
            warn.append(f"story {i}: average sentence {avg:.1f} words (guide 10-21)")
        if hard > 3:
            warn.append(f"story {i}: many long words ({hard:.1f}%, guide about 1%)")
        if sum(fear) / 3 > 12:
            warn.append(f"story {i}: too many fear words, show the event instead")
        if fear[0] > fear[2]:
            warn.append(f"story {i}: more fear words at the start than at the end")
        if INTRO.search(p):
            warn.append(f"story {i}: channel intro or subscribe talk inside the story")
        for m in CLICHE.finditer(p):
            warn.append(f"story {i}: worn phrase '{m.group(0)}'")
        if len(NOTX.findall(p)) > n / 700:
            warn.append(f"story {i}: 'not X. It was Y.' used {len(NOTX.findall(p))} times")
    c = len(words(closing))
    if not c:
        warn.append("no '## Closing' with the invitation to send stories")
    elif c > 75 or "description" not in closing.lower():
        warn.append(f"closing: {c} words (guide 60), and it must point to the description")
    total, goal = sum(x[0] for x in stats) + c, a.minutes * a.wpm
    print(f"Closing: {c} words\nTotal: {total} words, {total / a.wpm:.1f} min, target {goal:.0f} words")
    if abs(total - goal) > goal * 0.1:
        warn.append(f"length is {(total - goal) / goal * 100:+.0f}% from target")
    for i in range(1, len(stats)):
        if abs(stats[i][1] - stats[i - 1][1]) < 1:
            warn.append(f"stories {i} and {i + 1} have the same sentence length, check that the voices differ")
    if a.source:
        k = 8
        src = [x.lower() for x in words(open(a.source, encoding="utf-8-sig").read())]
        grams = {tuple(src[j:j + k]) for j in range(len(src) - k + 1)}
        out = [x.lower() for x in words(" ".join(stories))]
        j = 0
        while j <= len(out) - k:
            if tuple(out[j:j + k]) in grams:
                e = j + k
                while e < len(out) and tuple(out[e - k + 1:e + 1]) in grams:
                    e += 1
                warn.append("copied from source: '" + " ".join(out[j:e])[:120] + "'")
                j = e
            else:
                j += 1
    print("\n".join("WARN " + x for x in warn) or "OK")
    return 1 if warn else 0


if __name__ == "__main__":
    sys.exit(main())
