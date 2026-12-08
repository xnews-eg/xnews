# X NEWS — النسخة الأولى

موقع إخباري عربي ثابت (HTML + CSS + JS) بدون أي build step. يفتح من أي استضافة ثابتة.

## التشغيل
- على أي استضافة ثابتة (Netlify / Cloudflare Pages / GitHub Pages / Vercel): ارفع الفولدر كما هو.
- محليًا: من داخل الفولدر شغّل `python3 -m http.server` ثم افتح `http://localhost:8000`.
- مهم: فتح `index.html` بالدبل كليك من الجهاز مش هيعرض الأخبار، لأن المتصفح بيمنع قراءة `data/articles.json` من ملف محلي.

## إضافة خبر جديد
كل الأخبار في ملف واحد: `data/articles.json`.
1. انسخ أي خبر موجود في المصفوفة `articles` وغيّر القيم.
2. `id` لازم يكون فريد (بالإنجليزي، بدون مسافات).
3. `category` لازم يكون واحد من مفاتيح `categories`: `breaking, egypt, world, sports, economy, trending, odd, video`.
4. حط الصورة في `assets/img/` واكتب مسارها في `image`.
5. داخل `body` كل عنصر سطر:
   - نص عادي = فقرة
   - `## عنوان` = عنوان فرعي
   - `> اقتباس` = اقتباس
   - `* عنصر` = عنصر في قائمة
6. حقول إضافية اختيارية: `featured` (الخبر الرئيسي)، `breaking` (يدخل شريط عاجل)، `video` + `duration`، `comments`، `views`، `tags`، `image_credit`.

شريط «عاجل» بيتغذى من `breaking_ticker` في نفس الملف.

## الصفحات
| الملف | الوظيفة |
| --- | --- |
| `index.html` | الرئيسية |
| `category.html?cat=KEY` | صفحة قسم (قالب واحد لكل الأقسام) |
| `article.html?id=ID` | صفحة خبر |
| `search.html?q=...` | البحث |
| `about.html` / `contact.html` / `privacy.html` | صفحات ثابتة |

## SEO
- title وdescription وog tags لكل صفحة، ويتم تحديثها بالجافاسكريبت في صفحة الخبر.
- `sitemap.xml` و`robots.txt` موجودين، بس محتاجين يتغير فيهم `https://example.com/` للدومين النهائي.
- صفحات الأخبار بتتبني بالجافاسكريبت، فجوجل بيقراها، لكن فيسبوك/واتساب مش بيقروا الـog tags الديناميكية. لو ده مهم، الخطوة الجاية توليد صفحات HTML لكل خبر.

## الخط
خط Cairo مستضاف محليًا في `assets/fonts/` (ملف variable لكل من العربي واللاتيني)، فمفيش أي اعتماد على Google Fonts وقت التشغيل.

## الصور
صور تجريبية حرة من Wikimedia Commons وPexels، ومصدر كل صورة مكتوب في `image_credit` وبيظهر تحت صورة الخبر، وقائمة كاملة في `data/image-credits.json`.

## اللي لسه محتاج قرار/تنفيذ قبل النشر
1. الدومين النهائي (sitemap/robots/og:url).
2. بريد حقيقي بدل `info@xnews.example` + رقم تواصل.
3. نموذج «اتصل بنا» حاليًا بيفتح برنامج البريد عند الزائر؛ لو عايزه يتبعت مباشرة محتاج خدمة نماذج (Formspree/Netlify Forms).
4. اشتراك النشرة محتاج خدمة بريد (Mailchimp/Buttondown) — حاليًا بيظهر رسالة تأكيد بس.
5. أسماء الكُتّاب في الأخبار التجريبية أسماء مؤقتة.
6. لو عايز أدوات تحليل (GA/Plausible) أو إعلانات حقيقية، تتضاف في الفوتر.

## توليد الصفحات ونشرها

الموقع بقى صفحات HTML ثابتة متولّدة مسبقًا. أي تعديل في الأخبار بيتعمل في `data/articles.json` وبعدها:

```
python3 generate.py          # يبني 30 صفحة: index.html + article-<id>.html + category-<key>.html + ...
```

بعد التوليد، انشر مجلد الموقع على Netlify (المشروع bejewelled-praline-d659e3).

الروابط المهمة:
- الرئيسية: `/`
- مقال: `/article-<id>.html`
- قسم: `/category-<key>.html`
- كل الأخبار: `/category.html`
- البحث: `/search.html` (الجافاسكريبت هنا فقط)

## إضافة دفعة أخبار جديدة (خطوات مكررة)

1. **اجمع الأخبار**: 6-10 أخبار في الدفعة (العدد الافتراضي بعد ديسمبر 2026، لأن النشر بقى أكتر من مرة في اليوم). من مصادر موثوقة (وكالات، صحف كبرى، بيانات رسمية). سجّل لكل خبر: العنوان، الملخص، 3-5 فقرات، القسم، اسم المصدر، ولينك المصدر.
2. **اكتب بصياغتك**: ممنوع النسخ الحرفي. الفقرة قصيرة (سطرين كحد أقصى)، واللينك والمصدر بيتكتبوا في آخر الخبر.
3. **الصور**: صور حرة فقط (Wikimedia Commons بترخيص CC0/CC BY/CC BY-SA أو Public Domain)، وسجّل اسم الصورة والمؤلف والترخيص في `image_credit`، وأضف الصورة في `assets/img/`.
4. **حدّث `data/articles.json`**:
   - كل خبر object فيه: `id` (إنجليزي قصير وفريد)، `title`، `summary`، `category` (breaking/egypt/world/sports/economy/trending/odd/video)، `image`، `date` (ISO بتوقيت +02:00)، `author`، `source`، `source_url`، `featured`، `breaking`، `tags`، `body` (قائمة فقرات، وتقدر تستخدم `## ` لعنوان فرعي و`> ` لاقتباس و`* ` لنقطة في قائمة)، `image_credit`.
   - حدّث `breaking_ticker` بأهم 3-4 عناوين.
5. **ولّد الصفحات**: `python3 generate.py` — بيبني كل صفحات HTML من جديد (مقال لكل خبر، صفحة لكل قسم، الرئيسية، sitemap، robots).
6. **امسح الصفحات القديمة**: لو شلت أخبار قديمة من الـJSON، امسح ملفاتها `article-<id>.html` قبل الرفع (generate.py مش بيمسحها لوحدها).
7. **ارفع**: commit + push على GitHub (ريبو `xnews-eg/xnews`)، وGitHub Pages بيبني لوحده في أقل من دقيقة.
8. **اتأكد**: افتح اللينك https://xnews-eg.github.io/xnews/ وشوف الأخبار ظاهرة، وافتح خبر وقسم، وتأكد إن اللينكات الداخلية مفيش فيها 404.

## ملاحظة عن الرفع (GitHub)
الـpush بيتم عبر SSH بـdeploy key مؤقت على الريبو نفسه (مش personal access token، لأن الـtokens بتنتهي/بتترفض).
الطريقة: اعمل مفتاح `ssh-keygen -t ed25519`، ضيف المفتاح العام من صفحة `Settings → Deploy keys → Add deploy key` مع تعليم «Allow write access» (الصفحة بتطلب تأكيد الباسورد بتاع الحساب)، وبعدها:
`git push ssh://git@github.com/xnews-eg/xnews.git main` مع `GIT_SSH_COMMAND="ssh -i <private-key>"`.
بعد الرفع، امسح الـdeploy key من نفس الصفحة، ومتحطش أي مفتاح خاص أو توكن في الريبو.
