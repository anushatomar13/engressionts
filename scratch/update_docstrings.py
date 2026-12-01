import re
import glob

model_titles = {
    'EnBEATSModel': 'EnBEATS: Engression-enhanced Neural Basis Expansion Analysis Time Series Forecasting.',
    'EnHiTSModel': 'EnHiTS: Engression-enhanced High-resolution Time Series Forecasting.',
    'EnTFTModel': 'EnTFT: Engression-enhanced Temporal Fusion Transformers.',
    'EnTiDEModel': 'EnTiDE: Engression-enhanced Time-series Dense Encoder.',
    'EnTSMixerModel': 'EnTSMixer: Engression-enhanced Time-Series Mixer.',
    'EnTransformerModel': 'EnTransformer: Engression-enhanced Transformer.',
    'EnRNNModel': 'EnRNN: Engression-enhanced Recurrent Neural Network.',
    'EnBlockRNNModel': 'EnBlockRNN: Engression-enhanced Block Recurrent Neural Network.',
    'EnTCNModel': 'EnTCN: Engression-enhanced Temporal Convolutional Network.',
    'EnDLinearModel': 'EnDLinear: Engression-enhanced Decomposition Linear Model.',
    'EnNLinearModel': 'EnNLinear: Engression-enhanced Normalized Linear Model.',
}

def clean_docstring(cname, doc):
    title = model_titles[cname]
    
    if 'Parameters\n        ----------' in doc:
        overview, rest = doc.split('Parameters\n        ----------', 1)
        param_header = 'Parameters\n        ----------'
    elif 'Parameters\n    ----------' in doc:
        overview, rest = doc.split('Parameters\n    ----------', 1)
        param_header = 'Parameters\n    ----------'
    else:
        overview = doc
        rest = ''
        param_header = ''

    lines = overview.strip().split('\n')
    cleaned_lines = []
    for l in lines:
        l_str = l.strip()
        if re.search(r'This is an implementation of', l_str, re.I):
            continue
        if re.search(r'An implementation of the', l_str, re.I):
            continue
        if re.search(r'as presented in \[\d+\]_', l_str):
            continue
        if re.search(r'as outlined in \[\d+\]_', l_str):
            continue
        if re.search(r'based on \[\d+\]_', l_str):
            continue
        if re.search(r'specifying a `?likelihood`? parameter', l_str, re.I):
            continue
        if re.search(r'by specifying a ``likelihood`` parameter', l_str, re.I):
            continue
        cleaned_lines.append(l)

    overview_text = '\n'.join(cleaned_lines).strip()
    paras = [p.strip() for p in re.split(r'\n\s*\n', overview_text) if p.strip()]

    if paras:
        paras[0] = title
    else:
        paras = [title]

    darts_line = "Many parameters follow from the standard Darts library."
    paras = [p for p in paras if p != darts_line]

    if len(paras) >= 3:
        paras.insert(3, darts_line)
    else:
        paras.append(darts_line)

    new_overview = '\n\n        '.join(paras)
    
    if 'References\n        ----------' in rest:
        rest_parts = rest.split('References\n        ----------')
        after_ref = rest_parts[1]
        if 'Examples\n        --------' in after_ref:
            ex_part = 'Examples\n        --------' + after_ref.split('Examples\n        --------')[1]
            rest = rest_parts[0] + ex_part
        else:
            rest = rest_parts[0]

    if param_header:
        new_doc = new_overview + '\n\n        ' + param_header + rest
    else:
        new_doc = new_overview + rest

    return new_doc

files = sorted(glob.glob('src/engressionts/models/*.py'))
for f in files:
    if f.endswith('__init__.py'): continue
    code = open(f, encoding='utf-8').read()
    
    for cname in model_titles:
        pattern = re.compile(rf'(class\s+{cname}[\s\S]*?def\s+__init__[\s\S]*?:\s*\n\s*""")([\s\S]*?)(""")', re.DOTALL)
        m = pattern.search(code)
        if m:
            prefix = m.group(1)
            old_doc = m.group(2)
            suffix = m.group(3)
            new_doc = clean_docstring(cname, old_doc)
            code = code[:m.start()] + prefix + new_doc + suffix + code[m.end():]
            print(f"Matched and updated {cname} in {f}")

    with open(f, 'w', encoding='utf-8') as out:
        out.write(code)

print("Done updating model __init__ docstrings.")
