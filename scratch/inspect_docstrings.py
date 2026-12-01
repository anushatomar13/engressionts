import glob
import re

model_titles = [
    'EnBEATSModel', 'EnHiTSModel', 'EnTFTModel', 'EnTiDEModel',
    'EnTSMixerModel', 'EnTransformerModel', 'EnRNNModel',
    'EnBlockRNNModel', 'EnTCNModel', 'EnDLinearModel', 'EnNLinearModel'
]

files = sorted(glob.glob('src/engressionts/models/*.py'))
for f in files:
    if f.endswith('__init__.py'): continue
    code = open(f, encoding='utf-8').read()
    for cname in model_titles:
        pattern = re.compile(rf'class\s+{cname}[\s\S]*?def\s+__init__[\s\S]*?:\s*\n\s*"""([\s\S]*?)"""', re.DOTALL)
        m = pattern.search(code)
        if m:
            doc = m.group(1).strip()
            paras = [p.strip() for p in re.split(r'\n\s*\n', doc) if p.strip()]
            print(f"=== {f} ({cname}) ===")
            for idx, p in enumerate(paras[:6]):
                first_row = p.split('\n')[0]
                print(f"  Paragraph {idx+1}: {first_row[:100]}")
            print()
