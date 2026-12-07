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
