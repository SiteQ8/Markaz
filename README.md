<!-- logo -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="about/logo-dark.svg">
    <img src="about/logo.svg" height="84" alt="Markaz">
  </picture>
</p>
<!-- /logo -->

# Markaz

Markaz publishes the cybersecurity controls issued in Kuwait as data, with the way each set was built and what is known to be missing from it. The page lets you search every control, read its requirement with the checks drawn from it, and see where it sits in NIST CSF 2.0, CIS Controls v8.1 and ISO/IEC 27001. It also indexes Ali AlEnezi's projects on GitHub, by field.

Open it at [siteq8.github.io/Markaz](https://siteq8.github.io/Markaz/). The page works in English and Arabic.

![The search and the four sets of data on the Markaz page](about/shot-en.webp)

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
```

The first command reads the list of repositories from GitHub and writes `data/catalog.json`. A repository that has no field in `scripts/taxonomy.py` is named in the log and left off the page until it gets one. The second command puts the data into `src/index.template.html` and writes `index.html`. It stops if an English description contains Arabic letters or an Arabic one contains a Latin word, so each language stays clean.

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

مركز ينشر ضوابط الأمن السيبراني الصادرة في الكويت في صورة بيانات، ومعها طريقة بناء كل مجموعة وما عرف أنه ناقص منها، وفي الصفحة تبحث في الضوابط كلها وتقرأ نص كل ضابط والفحوص المشتقة منه وما يقابله في ثلاثة أطر دولية.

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
## The author and the book

<a href="https://cyberingulf.3li.info/"><img src="about/books-en.webp" width="360" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Markaz is by [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait who leads security architecture at one of the largest financial institutions in the country and chairs cybersecurity risk committees in the financial sector in Kuwait and the Arabian Gulf.

Its information is used to update his textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). The figures the book gives on the national controls are counted from this data by a script, and they are counted again if the Decision is amended. It adds:

- The regulator’s own terms in Arabic and English (chapter 3, National Cybersecurity Governance)
- The text of the 44 national controls, each with its place in three international frameworks (chapter 4, Laws, Regulations, and Standards)
- A measure of what the cloud appendix repeats and what it adds (chapter 8, Network and Cloud Security, Residency and Sovereignty)
- Where the national controls meet the central bank framework, and where similar wording misleads (chapter 17, Financial Services Security)

The [About page](https://siteq8.github.io/Markaz/about/) shows where each of these lands in the book.

<br clear="both">

<div dir="rtl">

## عن الأداة والكتاب

<a href="https://gulfcyber.3li.info/"><img src="about/books-ar.webp" width="360" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

مركز ينشر الضوابط الكويتية للأمن السيبراني في صورة بيانات تبحث فيها وتستشهد بها، ويفهرس مشاريع علي العنزي على GitHub.

الأداة من إعداد [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات يقود هندسة الأمن في إحدى كبرى المؤسسات المالية في الكويت، ويرأس لجانا لمخاطر الأمن السيبراني في القطاع المالي في الكويت والخليج العربي.

تستخدم معلومات الأداة في تحديث كتابه [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/).

الأرقام التي يذكرها الكتاب عن الضوابط الوطنية يحسبها برنامج من هذه البيانات، فإذا عدل القرار أعيد حسابها.

- مصطلحات الجهة المنظمة نفسها بالعربية والإنجليزية (الفصل 1، مدخل إلى أمن المعلومات)
- نص الضوابط الوطنية الأربعة والأربعين، وما يقابل كلا منها في ثلاثة أطر دولية (الفصل 4، الحوكمة والسياسات والأطر والامتثال)
- أين تلتقي الضوابط الوطنية بإطار البنك المركزي، وأين لا يكفي تشابه النصين (الفصل 4، الحوكمة والسياسات والأطر والامتثال)
- قياس لملحق السحابة يبين ما كرره من المتن وما أضافه (الفصل 10، أمن الحوسبة السحابية)

في [صفحة عن الأداة](https://siteq8.github.io/Markaz/about/ar/) موضع كل إضافة من فصول الكتاب.

<br clear="both">

</div>
<!-- /about -->

## Licence

MIT. Each project in the index carries its own licence, shown beside it. The text of the controls belongs to the authorities that issued them and is reproduced for reference.
