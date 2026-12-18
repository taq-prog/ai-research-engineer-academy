#!/usr/bin/env python3
"""Build the Anki mini-app's card files from the week-001 quizzes (*.md).

Front = the question, its code (if any) and the answer options; back = the correct
answer and the explanation (multi-select answers become "A, C, D").

The output is the format the Anki mini-app on the X4 Pro reads: a <prefix>_info.txt
plus shards <prefix>_c<NNN>.txt with `per` cards each, a card per line
"id<TAB>front<TAB>back" ("\n" for a line break). Self-contained: only the standard
library, no app files needed.

  python3 make_anki_deck.py
"""
import csv, glob, html, os, re, time

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = 'Week 001 Quizzes'              # the deck name shown on the reader
# The prefix names the deck's files on the reader, and the app keeps the study progress in files
# named after the same prefix (<prefix>_st.txt, <prefix>_p000.txt). The reader takes file names
# of a-z 0-9 . _ - only: a capital in the prefix makes it refuse those files, so the deck is
# studied from the first card again every day. Hence lower case, letters and digits only.
PREFIX = re.sub(r'[^a-z0-9]', '', NAME.lower())[:16] or 'deck'
PER_SHARD = 200                        # like the app's converter: reads whole files only
MAX_CHARS = 800                        # longest side of a card


# --- text handling: the reader's conventions (plain text, "\n" escaped, no HTML)
def clean(s):
    s = re.sub(r'(?is)<(style|script)\b.*?</\1>', '', s)
    s = re.sub(r'(?i)<br\s*/?>|</(div|p|li|tr|h\d)>', '\n', s)
    s = re.sub(r'(?i)<li\b[^>]*>', '- ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r'\[sound:[^\]]*\]', '', s)
    s = html.unescape(s).replace('\xa0', ' ')
    lines = [re.sub(r'[ \t]+', ' ', l).strip() for l in s.split('\n')]
    out = []
    for l in lines:
        if l or (out and out[-1]):
            out.append(l)
    return '\n'.join(out).strip()


def esc(s):
    return s.replace('\\', '\\\\').replace('\t', ' ').replace('\r', '').replace('\n', '\\n')


def cut(s, n):
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


# --- the quizzes
#
# Three layouts are in use, so every quiz is read by the one that fits it:
#   A) "### N. Question" blocks and one "## Answer Key and Explanations" table at the end
#      (quiz-01 … quiz-04-intermediate);
#   B) "### N. Question" blocks that carry their own "**Correct answer: X**", with a short
#      "## Answer key" table at the end (quiz-05-fresh … quiz-19);
#   C) "## Question N — Title" blocks with "**Correct answer: X**" and a short table
#      (quiz-04-fresh, quiz-05-intermediate, quiz-06 … quiz-09).
# B and C share the inline answer; only the question marker and the title line differ.
ANSWER_KEY_RE = re.compile(r'^## Answer Key\b.*$', re.M)
ANSWER_KEY_ANY_RE = re.compile(r'^## Answer key\s*$', re.M | re.I)
CODE_FENCE_RE = re.compile(r'^\s*(```|~~~)')


def _split_answer_key(data, path):
    """(body, key): the questions and the trailing answer-key table. The table may be titled
    "## Answer Key and Explanations" (A) or "## Answer key" (B, C)."""
    m = ANSWER_KEY_RE.search(data) or ANSWER_KEY_ANY_RE.search(data)
    if not m:
        raise SystemExit(f'{path}: expected an "## Answer Key" section')
    return data[:m.start()], data[m.end():]


def _key_rows(key):
    """{number: (letters, explanation)} from the answer-key table: '| N | B | … |'."""
    ans = {}
    for num, letters, expl in re.findall(r'^\|\s*(\d+)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|', key, flags=re.M):
        ans[int(num)] = (letters.strip(), expl.strip())
    return ans


def _question_lines(block):
    """The question text: its lines, without code fences and the '---' separators."""
    lines = []
    for l in block.split('\n'):
        s = l.rstrip()
        if CODE_FENCE_RE.match(s) or s.strip() == '---':
            continue
        if s.strip():
            lines.append(s.strip())
    return lines


def parse_inline(path, data):
    """Layouts B and C: each question carries '**Correct answer: X**' and its option
    explanations; the trailing table only repeats the letter and names the topic."""
    body, key = _split_answer_key(data, path)
    qs, inline, expl = {}, {}, {}
    for p in re.split(r'^#{2,3} (?:Question\s+)?', body, flags=re.M)[1:]:
        m = re.match(r'(\d+)\s*[.—–-]\s*(.*)\n', p, re.S) or re.match(r'(\d+)\.\s*(.*)\n', p, re.S)
        if not m:
            continue
        n = int(m.group(1))
        rest = m.group(2)
        # the title is the first line of the heading; "(Single-select)" and the like are markers
        title = rest.split('\n', 1)[0]
        title = re.sub(r'\s*[（(][^)）]*[)）]\s*$', '', title).strip()
        rest = rest.split('\n', 1)[1] if '\n' in rest else ''
        # the question body: up to its own "**Correct answer" / "**Option explanations" / "**Hint"
        q = re.split(r'^\*\*(?:Correct answers?|Option explanations|Hint|Explanation)', rest, flags=re.M)[0]
        qs[n] = (title, _question_lines(q))
        ca = re.search(r'^\*\*Correct answers?:\s*([^\n*]+)', rest, flags=re.M)
        inline[n] = ca.group(1).strip() if ca else ''
        # the explanation the question carries: the list under "**Option explanations:**"
        oe = re.search(r'^\*\*Option explanations?:\*\*\s*\n?(.*?)(?=^\*\*(?:Hint|Explanation)|\n---|\Z)',
                       rest, flags=re.M | re.S)
        expl[n] = oe.group(1).strip() if oe else ''
    table = _key_rows(key)
    ans = {}
    for n in sorted(qs):
        letters = inline.get(n) or (table.get(n) or ('', ''))[0]
        letters = re.split(r'\s+[—–-]\s+', letters)[0].strip()      # "B — False" -> "B"
        # the table's third column is the topic; the explanation is the inline list
        ans[n] = (letters, expl.get(n) or (table.get(n) or ('', ''))[1])
    if sorted(qs) != sorted(ans):
        raise SystemExit(f'{path}: questions {sorted(qs)} vs answers {sorted(ans)} do not match')
    return qs, ans


def parse_legacy(path, data):
    """Layout A: '### N. Question' blocks; the answer and its explanation are in the table."""
    body, key = _split_answer_key(data, path)
    qs = {}
    for p in re.split(r'^### ', body, flags=re.M)[1:]:
        m = re.match(r'(\d+)\. *(.*)\n', p, flags=re.S)
        if not m:
            continue
        n, rest = int(m.group(1)), m.group(2)
        rest = re.sub(r'^\*[^*]*\*\s*', '', rest)          # a leading *(Single select)* marker
        title, mid = rest.split('\n', 1)
        title = re.sub(r'\s*\*[^*]*\*$', '', title).strip()   # or a trailing *(Select all…) marker
        title = re.sub(r'\s*[（(][^)）]*[)）]\s*$', '', title).strip()
        lines = [l.strip() for l in mid.split('\n') if l.strip() and not l.startswith('```')]
        qs[n] = title.strip(), lines
    ans = _key_rows(key)
    if sorted(qs) != sorted(ans):
        raise SystemExit(f'{path}: questions {sorted(qs)} vs answers {sorted(ans)} do not match')
    return qs, ans


def parse(path):
    data = open(path, encoding='utf-8').read()
    if re.search(r'^\*\*Correct answers?:', data, flags=re.M):
        return parse_inline(path, data)
    return parse_legacy(path, data)


def quiz_order(path):
    """The order the quizzes go into the deck. The app keeps the study progress by a card's
    *place* in the deck, so the order matters: new sets are appended after the ones already
    published, and a "-fresh" set that shares a number (quiz-04-fresh) follows its own number
    (quiz-04) rather than jumping in front of it and shifting every card the reader has studied."""
    base = os.path.basename(path)
    m = re.match(r'quiz-(\d+)', base)
    num = int(m.group(1)) if m else 999
    return (num, 1 if '-fresh-' in base else 0, base)


def main():
    quizzes = sorted(glob.glob(os.path.join(HERE, 'quiz-*.md')), key=quiz_order)
    rows = []
    for md in quizzes:
        qs, ans = parse(md)
        for n in sorted(qs):
            title, lines = qs[n]
            letters, expl = ans[n]
            rows.append([clean(title + '\n' + '\n'.join(lines)), clean(f'Answer: {letters}\n{expl}')])
    # the plain "front<TAB>back" list, useful for Anki Desktop too
    with open(os.path.join(HERE, 'week001_deck.tsv'), 'w', encoding='utf-8', newline='') as f:
        csv.writer(f, delimiter='\t').writerows(rows)

    cards = [('L%d' % (k + 1), cut(f, MAX_CHARS), cut(b, MAX_CHARS)) for k, (f, b) in enumerate(rows)
             if f and b]
    per = max(100, -(-len(cards) // 300))                  # 512 files max on the reader; 300 decks
    shards = -(-len(cards) // per)
    out = os.path.join(HERE, 'out')
    os.makedirs(out, exist_ok=True)
    for fn in os.listdir(out):
        if fn.startswith(PREFIX + '_'):
            os.remove(os.path.join(out, fn))
    for s in range(shards):
        with open(os.path.join(out, f'{PREFIX}_c{s:03d}.txt'), 'w', encoding='utf-8', newline='\n') as f:
            for cid, front, back in cards[s * per:(s + 1) * per]:
                f.write(f'{esc(cid)}\t{esc(front)}\t{esc(back)}\n')
    with open(os.path.join(out, f'{PREFIX}_info.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(f'name={NAME}\ncards={len(cards)}\nshards={shards}\nper={per}\n'
                f'source={", ".join(os.path.basename(q) for q in quizzes)}\n'
                f'built={time.strftime("%Y-%m-%d %H:%M")}\n')
    print(f'{NAME}: {len(cards)} cards in {shards} file(s) (prefix {PREFIX})')
    print(f'copy {out}{os.sep}{PREFIX}_* into the Anki app folder on the reader')


if __name__ == '__main__':
    main()
