# <img src="about/mark.svg" width="36" height="36" alt="" align="center"> Markaz

<!-- film -->
![Ten seconds of Markaz: a search for personal email brings up control PR-2.1 with its text and its checks](about/flow.gif)

Search Kuwait’s cybersecurity controls by a word, and take the control with its text and its number.

**[Open it](https://siteq8.github.io/Markaz/)** | [How it works](https://siteq8.github.io/Markaz/about/) | [بالعربية](#مركز-بالعربية)
<!-- /film -->

The controls are published here as data, with the way each set was built and what is known to be missing from it. Every national control shows the requirement as it was issued, the checks drawn from it, and its place in NIST CSF 2.0, CIS Controls v8.1 and ISO/IEC 27001. The page works in English and Arabic, and also indexes Ali AlEnezi's projects on GitHub, by field.

## The data

| Set | What it holds | Records | Files |
| --- | --- | --- | --- |
| [`kw-nbcc`](corpus/kw-nbcc/) | National Basic Cybersecurity Controls, Decision No. 2 of 2026 of the National Cyber Security Center | 44 controls | JSON, CSV |
| [`kw-corf`](corpus/kw-corf/) | Cyber and Operational Resilience Framework v1.0 of the Central Bank of Kuwait | 874 of its 875 controls | JSON, CSV |
| [`kw-lexicon`](corpus/kw-lexicon/) | Security terms in Arabic and English, taken or worked out from the national controls | 272 pairs | JSON, CSV |
| [`kw-crosswalk`](corpus/kw-crosswalk/) | Pairs that may match between the two sets of controls, none of them reviewed | 215 pairs | JSON |

Each `kw-nbcc` record keeps the text quoted from the Annex apart from the analysis added here, and the build stops if the two are ever mixed. The [guide to the data](corpus/README.md) explains that rule and lists the known gaps.

## Building the page

```
GITHUB_TOKEN=your_token python3 scripts/build_catalog.py
python3 scripts/build_site.py
node scripts/check_page.mjs
```

The first command reads the list of repositories from GitHub and writes `data/catalog.json`. A repository that has no field in `scripts/taxonomy.py` is named in the log and left off the page until it gets one. The second command puts the data into `src/index.template.html` and writes `index.html`. It stops if an English description contains Arabic letters or an Arabic one contains a Latin word, so each language stays clean. The third checks the search: every control answers to its number, and an Arabic word is found however its hamza is typed.

Edit the template, the taxonomy and the two description files in `data/`. Leave `index.html` alone, because it is written again every Sunday by the workflow.

The page makes no request to any other site, and it opens from a local copy.

## Rebuilding the data

```
node scripts/build_corpus.mjs /path/to/Kuwait-NBCC
python3 scripts/build_crosswalk.py
python3 scripts/build_lexicon.py
python3 scripts/build_coverage.py
python3 scripts/validate_corpus.py
```

## Research notes

Four notes are in [`publications/`](publications/), each in both languages: licence files that no tool reads, a tested method for proposing crosswalks, an Arabic security vocabulary taken from a regulator, and what the cloud appendix of the national controls adds. The [charter](CHARTER.md) says what the centre works on and how it publishes.

<div dir="rtl">

## مركز بالعربية

<!-- film-ar -->
![عشر ثوان من مركز، تكتب «البريد الشخصي» فيخرج الضابط PR-2.1 بنصه وفحوصه](about/flow-ar.gif)

ابحث بكلمة في الضوابط الكويتية للأمن السيبراني، وخذ الضابط بنصه ورقمه.

**[افتحها](https://siteq8.github.io/Markaz/)** | [شرحها](https://siteq8.github.io/Markaz/about/ar/)
<!-- /film-ar -->

تنشر الضوابط هنا بيانات ومعها طريقة بناء كل مجموعة وما عرف أنه ناقص منها، وفي كل ضابط وطني نصه كما صدر ثم الفحوص المستخرجة منه وما يقابله في ثلاثة أطر دولية.

| المجموعة | ما فيها | السجلات |
| --- | --- | --- |
| `kw-nbcc` | الضوابط الوطنية الأساسية للأمن السيبراني، القرار رقم 2 لسنة 2026 | 44 ضابطا |
| `kw-corf` | إطار المرونة السيبرانية والتشغيلية لبنك الكويت المركزي، الإصدار 1.0 | 874 ضابطا من 875 |
| `kw-lexicon` | مصطلحات أمنية بالعربية والإنجليزية من نص الضوابط الوطنية | 272 زوجا |
| `kw-crosswalk` | أزواج قد تتقابل بين المجموعتين ولم يراجع أي منها | 215 زوجا |

يفصل كل سجل في المجموعة الأولى بين النص المنقول من الملحق والتحليل الذي أضيف هنا، ويتوقف البناء إذا اختلط الاثنان، وفي [دليل البيانات](corpus/README.md) تفصيل ذلك وما ينقص البيانات.

يعاد بناء الصفحة كل يوم أحد من بيانات GitHub، ولذلك يكون التعديل في القالب وفي ملفي الوصف داخل مجلد `data` ولا يكون في `index.html`.

والأوراق البحثية الأربع في مجلد [`publications`](publications/) باللغتين، و[ميثاق المركز](CHARTER.md) يذكر ما يعمل عليه وكيف ينشره.

</div>

<!-- about -->
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

The chapter on laws and standards in my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/), works from these controls. A script counts every figure it gives about them from this data, so if the Decision is amended I count again.

Markaz is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## في كتابي

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

فصل الحوكمة في كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/) يقوم على هذه الضوابط، وكل رقم يذكره عنها يحسبه برنامج من هذه البيانات، فإذا عدل القرار أعدت الحساب.

مركز من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## Licence

MIT. Each project in the index carries its own licence, shown beside it. The text of the controls belongs to the authorities that issued them and is reproduced for reference.
