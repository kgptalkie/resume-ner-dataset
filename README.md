# Resume NER Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](LICENSE)
[![Dataset on Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Dataset-resume--ner-yellow)](https://huggingface.co/datasets/kgptalkie/resume-ner)
[![Model on Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Model-distilbert--resume--ner-blue)](https://huggingface.co/kgptalkie/distilbert-resume-ner)
![Resumes](https://img.shields.io/badge/resumes-550-green)
![Labels](https://img.shields.io/badge/labels-10-green)

550 one-page resumes as PDF, each with its text and the exact position of every name, skill, company and degree.
Use it to train a model that reads a resume and fills in a clean record.

![Eight of the resumes](preview.png)

**Contents:** [Load it](#load-it) | [Splits](#splits) | [Labels](#labels) | [Files](#files) | [Baseline](#baseline) |
[Real or invented?](#real-or-invented) | [Limits](#limits) | [Citation](#citation) | [License](#license)

## Load it

From [Hugging Face](https://huggingface.co/datasets/kgptalkie/resume-ner), with `pip install datasets`:

```python
from datasets import load_dataset

dataset = load_dataset("kgptalkie/resume-ner")
```

Or from this repo, with plain Python:

```bash
git clone https://github.com/kgptalkie/resume-ner-dataset.git
cd resume-ner-dataset
python examples/quickstart.py
```

One row looks like this (text and entities cut short):

```python
{
    "id": "resume_0451",
    "new": False,
    "text": "Divya Zhang\ndivya_zhang94@gmail.com\n|\n(617) 555-0169 ...",
    "entities": [
        {"start": 0, "end": 11, "label": "NAME", "text": "Divya Zhang"},
        {"start": 12, "end": 35, "label": "EMAIL", "text": "divya_zhang94@gmail.com"},
    ],
}
```

- `text` is what [PyMuPDF](https://pymupdf.readthedocs.io) reads from `pdf/<id>.pdf`.
- `start` and `end` count characters in `text`. When an entity runs over two lines, `text[start:end]` has a line break
  where the entity's own `text` has a space.
- `new` is `True` for the harder half of the test split (see below).

## Splits

| Split | Resumes | What is in it |
|---|---|---|
| train | 400 | nine page designs, eight professions |
| validation | 50 | the same designs and professions |
| test, `new` = `False` | 50 | the same designs, but people, companies and universities that are not in train |
| test, `new` = `True` | 50 | three page designs and two professions (teacher, supply chain) that are not in train |

Report the two halves of the test split separately. The second half is much harder.

## Labels

| Label | Entities | | Label | Entities |
|---|---|---|---|---|
| SKILL | 12,391 | | GRAD_YEAR | 985 |
| LOCATION | 2,382 | | COLLEGE | 985 |
| TITLE | 2,271 | | NAME | 550 |
| COMPANY | 1,832 | | EMAIL | 550 |
| DEGREE | 985 | | PHONE | 550 |

Not labelled: job dates, certificates, spoken languages and awards.

## Files

| Path | What it holds |
|---|---|
| `data/` | the three splits, one resume per line |
| `pdf/` | the 550 resumes, `resume_0001.pdf` to `resume_0550.pdf` |
| `records/records.jsonl` | the facts behind each resume: jobs, dates, skills, page design, profession |
| `examples/quickstart.py` | loads the files, prints one resume and checks every label |

## Baseline

[distilbert-resume-ner](https://huggingface.co/kgptalkie/distilbert-resume-ner) is `distilbert-base-uncased`, trained for four
epochs on the train split. An entity counts as correct only when its label, start and end are all right.

| Test half | F1 |
|---|---|
| page designs and professions from training | 0.995 |
| new page designs and professions | 0.697 |

## Real or invented?

The people, their jobs and their numbers are invented. The names of companies, universities, degrees and cities are real,
and nothing here says anything true about them. The phone numbers use the 555-01xx range that is kept for fiction, and the
Gmail addresses contain an underscore, which Gmail does not allow, so they belong to nobody.

## Limits

- The resumes are in English, one page long and cleanly laid out. Real resumes are messier.
- A good score here does not make a model fit to judge real people. Keep a human in every hiring decision.
- Many resumes are longer than 512 tokens (the longest is 689 with the uncased DistilBERT tokenizer), so a BERT-style model has
  to read them in windows.

## Citation

```bibtex
@misc{kgptalkie_resume_ner_2026,
  author = {{KGP Talkie}},
  title  = {Resume NER: 550 resume PDFs with labelled entities},
  year   = {2026},
  url    = {https://huggingface.co/datasets/kgptalkie/resume-ner}
}
```

## License

[CC BY 4.0](LICENSE). You may use, share and change the dataset, also in commercial work, when you credit KGP Talkie.
