"""Assemble and verify the local Vietnamese edition; no network dependencies."""
from pathlib import Path
import re

base = Path(__file__).resolve().parent
dest = base.parents[1] / 'tai-lieu-tieng-viet/05-owasp-asvs-v4.0.3'
license_note = 'Bản tiếng Việt không chính thức, phái sinh từ [OWASP ASVS v4.0.3](https://github.com/OWASP/ASVS/tree/v4.0.3/4.0/en). © 2008–2021 The OWASP Foundation. [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).'
read = lambda p: p.read_text(encoding='utf-8-sig')
files = sorted((base/'vi').glob('*.md'))
assert len(files) == 22 and [p.name for p in files] == sorted(p.name for p in (base/'en').glob('*.md'))
pattern = re.compile(r'^\|\s*\*\*(?:\d+\.\d+\.\d+|C\.\d+)\*\*')
def rows(text):
    return [[c.strip() for c in line.strip().strip('|').split('|')] for line in text.splitlines() if pattern.match(line)]

toc, parts, active, retired = [], [], [], []
checks = ['# Checklist OWASP ASVS 4.0.3', license_note, 'Chọn mức đánh giá và lưu kết quả, bằng chứng, người đánh giá cho từng mã; nếu không áp dụng, ghi lý do. ✓ = bắt buộc; o = khuyến nghị; — = ô trống trong nguồn. Giữ nguyên điều kiện riêng tại từng mức. Phụ lục C là phần IoT riêng, không cộng vào V1–V14.']
for i, path in enumerate(files, 1):
    vi, en = read(path), read(base/'en'/path.name)
    title = next(l[2:] for l in vi.splitlines() if l.startswith('# ') and l[2:].strip())
    toc.append(f'- [{title}](#phan-{i})')
    parts.append(f'<a id="phan-{i}"></a>\n\n' + vi.strip().replace('../images/', '../../sources/owasp-asvs-v4.0.3/images/'))
    local, original = rows(vi), rows(en)
    assert len(local) == len(original), path
    if local:
        checks.append('## '+title)
    for v, e in zip(local, original):
        key = v[0].strip('*')
        assert v[0] == e[0] and key not in active + retired
        if key == '3.3.2':  # Level cells are translated durations, not simple marks.
            assert v[2:5] == ['30 ngày', '12 giờ hoặc 30 phút không hoạt động, 2FA tùy chọn', '12 giờ hoặc 15 phút không hoạt động, kèm 2FA'] and v[5:] == e[5:]
        else:
            assert v[2:] == e[2:], key
        if e[1].startswith('[DELETED'):
            retired.append(key)
            continue
        active.append(key)
        labels = ['L1','L2','L3'] + (['Từ phiên bản'] if key.startswith('C.') else ['CWE','NIST'])
        metadata = ' · '.join(f'{name}: {value or "—"}' for name,value in zip(labels,v[2:]))
        checks.append(f'- [ ] **{key}** {v[1]}  \n  {metadata}')
checks.extend(['## Mã đã xóa trong bản gốc (không đánh giá)', ', '.join(retired)])
outputs = {'ban-dich-hop-nhat.md': '\n\n'.join(['# OWASP ASVS 4.0.3 – Bản dịch tiếng Việt đầy đủ', license_note, '## Mục lục', '\n'.join(toc), '\n\n---\n\n'.join(parts)]), 'checklist.md': '\n\n'.join(checks)}
for name, text in outputs.items():
    path = dest/name
    path.write_text(text+'\n', encoding='utf-8')
    assert read(path) == text+'\n'
assert re.findall(r'^- \[ \] \*\*([\dC.]+)\*\*', read(dest/'checklist.md'), re.M) == active
print('Verified sections:', len(parts), 'core:', sum(not k.startswith('C.') for k in active), 'IoT:', sum(k.startswith('C.') for k in active), 'retired:', len(retired))
