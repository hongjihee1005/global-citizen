#!/usr/bin/env python3
"""모든 쪽의 꼬리말 끝에 저작권 안내 한 줄을 넣습니다(여러 번 실행해도 안전): python3 _tools/copyright.py"""
import pathlib, re
R = pathlib.Path(__file__).resolve().parents[1]
U = 'https://hongjihee1005.github.io/hong_teacher/copyright.html'
L = ('<!--hj-cr--><p class="hj-crl" style="font-size:14px;margin:8px 0 0"><style>.hj-c::before{content:"\\a9  "}</style><span class="hj-c">초등교사 홍지희.</span> 수업에는 자유롭게 쓰실 수 있습니다. 허락 없이 고쳐서 나누거나, 다른 곳에 올리거나, 파는 것은 안 됩니다. '
     f'<a href="{U}" target="_blank" rel="noopener" style="color:inherit;font-weight:600;white-space:nowrap">저작권 안내</a></p><!--/hj-cr-->')
n = 0
for f in sorted(R.rglob('*.html')):
    if '.git' in f.parts: continue
    o = f.read_text(encoding='utf-8'); s = re.sub(r'<!--hj-cr-->.*?<!--/hj-cr-->', '', o, flags=re.S)
    i = s.find('<footer class="hjfoot">'); j = s.find('</footer>', i)
    if i >= 0 and j > 0: s = s[:j] + L + s[j:]
    else: print('꼬리말 없음', f.relative_to(R))
    if s != o: f.write_text(s, encoding='utf-8'); n += 1
print(n, '쪽')
