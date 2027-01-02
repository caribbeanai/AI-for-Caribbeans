<p align="center"><img src="assets/ai-for-caribbeans-cover.png" alt="AI for Caribbeans cover by Adrian Dunkley" width="310" /></p>

# AI for Caribbeans

By [Adrian Dunkley](https://adriandunkley.net/)

## Table of contents

[Find your age group](#who-this-is-for) · [Six courses](#courses) · [Country profiles](countries/README.md) · [Prompt templates](prompt-templates/README.md) · [English and Spanish language model books](books/caribbean-llm-foundations/README.md)

### [Two boxes or two dozen?](field-course/README.md)

A stallholder in Saint Lucia has 36 mangoes, eight of them green. A buyer wants two dozen and no green ones. Work out what the seller can promise, then catch two mistakes an accuracy score can hide.

[Worksheet](field-course/market-sheet.md) · [Notebook](field-course/practice.ipynb) · [Python](field-course/practice.py)

Learn how artificial intelligence works with examples from Caribbean farms, classrooms and households. Compare forecasts, examine how a language model handles a local expression and check the answer before you use it.

## Who this is for

| Audience | What you get |
|----------|--------------|
| [Kids (ages 7-12)](audiences/kids/README.md) | Story based lessons, simple games, no code first then beginner Python |
| [Teens (ages 13-18)](audiences/teens/README.md) | Build your first model, chatbots in patois, school project ideas |
| [Young Adults (ages 19-30)](audiences/young-adults/README.md) | Career paths, portfolio projects, freelance AI work, side hustles |
| [Working Professionals](audiences/working-professionals/README.md) | Apply AI in your job: banking, tourism, public sector, agriculture |
| [Retirees](audiences/retirees/README.md) | Use AI safely, write letters, manage health, avoid scams, stay sharp |

## Courses

Start with the foundations or choose a course by task. Use the practice data to learn the method before working with local records.

1. [Foundations of AI](courses/01-foundations/README.md). What AI is, what it is not, how it works under the hood.
2. [Supervised Machine Learning](courses/02-supervised-ml/README.md). Predict rainfall in Saint Lucia, classify mangoes, forecast tourist arrivals.
3. [Unsupervised Machine Learning](courses/03-unsupervised-ml/README.md). Cluster Caribbean dialects, segment customers at a Bridgetown supermarket.
4. [Deep Learning](courses/04-deep-learning/README.md). Image models for coral reef health, audio models for bird calls.
5. [Large Language Models](courses/05-llms/README.md). How they work, how to fine tune, how to ground them in local knowledge.
6. [Generative AI](courses/06-genai/README.md). Build apps, write code, generate images and music with a Caribbean twist.

## Applications

Each application includes code to explore a regional question. Treat the results as learning exercises.

- [Climate Change](applications/climate-change/README.md). Hurricane intensity, sea level rise, coral bleaching.
- [Personal Finance](applications/personal-finance/README.md). Budgeting in JMD, TTD, BBD, XCD, USD. Remittance optimisation.
- [Agriculture](applications/agriculture/README.md). Yield prediction, pest detection, irrigation timing.
- [Tourism](applications/tourism/README.md). Demand forecasting, sentiment from reviews, dynamic pricing.
- [Health](applications/health/README.md). Diabetes risk, dengue forecasting, mental health chatbots.
- [Disaster Preparedness](applications/disaster-preparedness/README.md). Evacuation routing, damage assessment from drone imagery.
- [Education](applications/education/README.md). Tutors that speak local dialects, CSEC and CAPE study aids.
- [Entrepreneurship](applications/entrepreneurship/README.md). Pricing tools, market research, customer support bots.

## Countries

Profiles for 24 Caribbean countries and territories. Each profile carries language and dialect notes, key facts, an AI use case tailored to that nation, and a dataset link.

[Browse the country index](countries/README.md).

## Datasets

Curated Caribbean datasets, including synthetic ones built from realistic regional patterns where public data is scarce. Start with the full index: [datasets/CATALOG.md](datasets/CATALOG.md). Load any dataset in one line with `from datasets.load import load`.

## Prompt Templates

Copy a prompt, remove private details and compare the result with a source you trust. See [prompt-templates/README.md](prompt-templates/README.md).

## Skills

Reusable Claude Code skills for common Caribbean workflows. See [skills/README.md](skills/README.md).

## Tutorials

Step-by-step exercises that connect concepts to code. See [tutorials/README.md](tutorials/README.md).

## How to use this repo

```bash
git clone https://github.com/caribbeanai/ai-for-caribbeans.git
cd ai-for-caribbeans
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Pick a course or an application, open the README, and follow it top to bottom. If you are new, start with [audiences](audiences) and choose the path that matches your stage of life.

## Repo map

```
ai-for-caribbeans/
  assets/              hero image and supporting graphics
  audiences/           guides for kids, teens, young adults, professionals, retirees
  courses/             six progressive courses, foundations to GenAI
  applications/        real world problems with working code
  countries/           profiles, facts, dialects, and tailored AI use cases
  datasets/            CSVs and JSON files used across the repo
  prompt-templates/    ready to use prompts for daily life and work
  skills/              packaged workflows for repeated tasks
  scripts/             utility Python scripts
  tutorials/           guided walkthroughs
```

## Style and ethics

- Plain English. We write the way people talk on the corner, in the office, and on the radio.
- Test a plausible mistake and record who can correct it.
- Privacy first. We never put real personal data in this repo.
- Open. Use this for school, work, business, or community projects.

## License

MIT. See [LICENSE](LICENSE).

## Author

Adrian Dunkley, the AI Boss. Founder, builder, and teacher. All content in this repository is authored by Adrian Dunkley.

<p align="center">
  <img src="assets/hero.svg" alt="AI for Caribbeans" width="100%"/>
</p>

## Citation and editions

[Cite this book](CITATION.cff) · [Attribution and integrity checks](ATTRIBUTION.md) · [DUNKLEY book directory](https://github.com/caribbeanai/The-AI-Playbook/blob/main/BOOKS.md)
