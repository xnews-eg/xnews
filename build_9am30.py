# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-30T09:00:00+02:00'; AUTH='قسم الأخبار'
def credit(img):
    k=img.split('/')[-1]; v=CR.get(k) or CR.get(k.rsplit('.',1)[0])
    if v is None: raise SystemExit('no credit '+k)
    if isinstance(v,str): return v
    return 'صورة أرشيفية: %s | %s / Wikimedia Commons | %s'%(v['file'].replace('File:',''),v['artist'],v['license'])
def art(id,cat,title,summary,body,image,source,url,featured=False,breaking=False,tags=None):
    return {'id':id,'category':cat,'image':image,'image_credit':credit(image),'author':AUTH,'date':DATE,
            'source':source,'source_url':url,'title':title,'summary':summary,'body':body,
            'featured':featured,'breaking':breaking,'tags':tags or []}
new=[]
new.append(art('economy-jazan-refinery-vessel-hit-dec30','economy',
 'استهداف ناقلة في مصفاة جازان بـ«مقذوف مجهول».. والحوثيون يعلنون 4 عمليات ضد السعودية',
 'هيئة بحرية بريطانية قالت إن الطاقم بخير ولا أثر بيئي، والدفاع المدني السعودي أطلق إنذارًا مبكرًا في جازان، فيما أعلن الحوثيون استهداف منشآت للطاقة ومطار أبها.',
 ['أفادت هيئة عمليات التجارة البحرية البريطانية، الأربعاء، بتعرض ناقلة في مصفاة جازان بالسعودية لاستهداف بـ«مقذوف مجهول»، نقلًا عن «مصدر موثوق»، بحسب بي بي سي عربي.',
  'وأضافت الهيئة في منشور على منصة إكس أن «الطاقم بخير ولم يتم تحديد أي تأثير بيئي»، فيما أطلق الدفاع المدني السعودي إنذارًا مبكرًا لمنطقة جازان للتحذير من خطر.',
  '## عمليات حوثية',
  'وأعلن الحوثيون شن أربع عمليات عسكرية ضد السعودية، بينها ثلاث ضد منشآت للطاقة، بالإضافة إلى استهداف مطار أبها الدولي.',
  'وتقع مصفاة جازان على البحر الأحمر على بعد نحو 70 كيلومترًا شمال الحدود اليمنية، وتُعد أحد المجمعات الصناعية الكبرى في المنطقة، ما يجعل استهدافها تطورًا خطيرًا في المواجهة.'],
 'assets/img/hormuz.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/cr4ggplw8pg9o',
 featured=True,breaking=True,tags=['السعودية','الحوثيون','نفط']))
new.append(art('world-trump-rubio-daily-cuba-talks-dec30','world',
 'ترامب: روبيو يجري محادثات يومية مع قادة كوبا.. وهافانا تنفي',
 'الرئيس الأمريكي قال إن وزير خارجيته يتحدث مع القيادة الكوبية يوميًا، بينما نفت هافانا إجراء أي محادثات ورفضت مزاعم تطوير أسلحة هجومية.',
 ['قال الرئيس الأمريكي دونالد ترامب إن وزير الخارجية ماركو روبيو يجري محادثات يومية مع قادة كوبا، بعد الضربات الأمريكية على هافانا، بحسب الجزيرة.',
  'لكن كوبا نفت إجراء أي محادثات مع الولايات المتحدة، ورفضت مزاعم ترامب بأنها كانت تطوّر أسلحة هجومية، مؤكدة تمسكها بموقفها بعد قطع العلاقات الدبلوماسية.',
  '## «هدف نهائي»',
  'وفي سياق متصل، كشف روبيو ما وصفه بـ«الهدف النهائي» لواشنطن في كوبا، بحسب CNN بالعربية، فيما قال السيناتور الديمقراطي عبدالرحمن السيد إن الأمر «لم يكن يومًا متعلقًا بتهديد وشيك».',
  'ويأتي ذلك بعد جلسة مجلس الأمن التي أدان فيها الأمين العام للأمم المتحدة الضربة ووصفها بأنها «انتهاك للقانون الدولي».'],
 'assets/img/new-havana.jpg','الجزيرة',
 'https://www.aljazeera.com/news/liveblog/2026/12/30/us-strikes-cuba-live-trump-says-rubio-in-talks-with-cuban-leaders',
 tags=['كوبا','أمريكا','روبيو']))
new.append(art('economy-google-gemini-code-stolen-dec30','economy',
 'جوجل: قراصنة سرقوا كودًا من نماذج Gemini للذكاء الاصطناعي',
 'الشركة أعلنت تعرضها لهجوم إلكتروني استهدف أكواد نماذجها، ما أثار مطالب بتوضيح طبيعة الاختراق وحجم ما سُرق.',
 ['أعلنت جوجل تعرضها لهجوم إلكتروني استهدف أكواد نماذج Gemini للذكاء الاصطناعي، في كشف أثار مطالب بمزيد من الوضوح حول طبيعة الاختراق، بحسب الجزيرة.',
  'ولم توضح الشركة حتى الآن حجم الأكواد المسروبة أو الجهة التي تقف وراء الهجوم، في وقت يتصاعد فيه التنافس على نماذج الذكاء الاصطناعي بين الشركات الكبرى.',
  '## مخاوف القطاع',
  'ويأتي الحادث بعد عام من الاختراقات الرقمية الكبيرة، وسط تحذيرات من أن سرقة الأكواد والنماذج أصبحت هدفًا رئيسيًا للجماعات المدعومة من دول.'],
 'assets/img/phone.jpg','الجزيرة',
 'https://www.aljazeera.com/economy/2026/12/30/google-says-hackers-stole-code-from-gemini-ai-models',
 tags=['جوجل','أمن سيبراني','ذكاء اصطناعي']))
new.append(art('economy-north-korea-crypto-7bn-dec30','economy',
 'سيول: كوريا الشمالية سرقت 7 مليارات دولار من العملات المشفرة في 2026',
 'جهاز المخابرات الكوري الجنوبي قال إن الحصيلة قياسية وتشمل سرقة «بينانس» في أكتوبر، وحذر من هجمات معتمدة على الذكاء الاصطناعي العام المقبل.',
 ['قال جهاز المخابرات في كوريا الجنوبية إن كوريا الشمالية سرقت ما قيمته 7 مليارات دولار من العملات المشفرة خلال 2026، في حصيلة وصفها بأنها قياسية، بحسب الجزيرة.',
  'وتشمل الحصيلة سرقة منصة «بينانس» في أكتوبر/تشرين الأول، وهي واحدة من أكبر عمليات الاختراق في القطاع.',
  '## تهديدات 2027',
  'وحذر الجهاز من أن بيونغ يانغ تعتزم استخدام الذكاء الاصطناعي في هجماتها الإلكترونية العام المقبل، في وقت تعاني فيه أسواق العملات المشفرة من تذبذب حاد.'],
 'assets/img/dollars.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/north-korea-stole-record-7bn-in-crypto-in-2026-seoul-spy-agency-says',
 tags=['كوريا الشمالية','عملات مشفرة','أمن']))
new.append(art('world-nigeria-truck-crash-41-killed-dec30','world',
 '41 قتيلًا على الأقل في انقلاب شاحنة بوسط نيجيريا',
 'الحادث وقع على طريق سريع في وسط البلاد، في وقت تتكرر فيه حوادث النقل الثقيل بسبب حمولات زائدة وسوء حالة الطرق.',
 ['قتل 41 شخصًا على الأقل في انقلاب شاحنة في وسط نيجيريا، بحسب الجزيرة.',
  'ولم تُعلن السلطات بعد التفاصيل الكاملة للحادث أو عدد المصابين، فيما هرعت فرق الطوارئ إلى موقع الانقلاب.',
  '## حوادث متكررة',
  'وتتكرر حوادث الطرق في نيجيريا بسبب الحمولات الزائدة وسوء حالة الطرق وقدم المركبات، ما يجعلها من أعلى دول العالم في وفيات الطرق.'],
 'assets/img/stock.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/30/at-least-41-killed-in-truck-crash-in-central-nigeria',
 tags=['نيجيريا','حوادث','طرق']))
new.append(art('world-f16-jets-collide-arizona-tarmac-dec30','world',
 'مقاتلتان F-16 تتصادمان على أرض مطار في أريزونا.. والطياران بسلام',
 'القوات الجوية الأمريكية قالت إن إحدى المقاتلتين اصطدمت بمؤخرة الأخرى أثناء سيرهما على المدرج، وإن الطيارين لم يصابا بأذى.',
 ['اصطدمت مقاتلتان من طراز F-16 على أرض مطار توسان الدولي في ولاية أريزونا، بعدما ارتطمت إحداهما بمؤخرة الأخرى أثناء سيرهما على المدرج، بحسب القوات الجوية الأمريكية نقلًا عن الجزيرة.',
  'وقالت القوات الجوية إن الطيارين خرجا من الحادث دون إصابات ظاهرة، وإن الحادث قيد التحقيق.',
  '## صور الحادث',
  'وأظهرت صور متداولة المقاتلتين مغطاتين برغوة مكافحة الحرائق على أرض المطار، في وقت لم تُعلن فيه القوات الجوية عن حجم الأضرار بالطائرتين.'],
 'assets/img/pentagon.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/two-f-16-fighter-jets-collide-on-tarmac-at-us-airport-in-arizona',
 tags=['أمريكا','طيران عسكري','حوادث']))
new.append(art('sports-new-zealand-rain-denied-melbourne-dec30','sports',
 'الأمطار تحرم نيوزيلندا من فوز تاريخي على أستراليا في ملبورن',
 'الاختبار الثالث انتهى بالتعادل بسبب المطر، لتفوت على «الكيويز» فرصة أول انتصار في سلسلة اختبارات بأستراليا منذ 1985-86.',
 ['انتهى الاختبار الثالث بين أستراليا ونيوزيلندا في ملبورن بالتعادل بسبب الأمطار التي أفسدت اليوم الخامس، بحسب الجزيرة.',
  'وكانت نيوزيلندا متقدمة 1-0 في السلسلة بعد فوزها بـ77 جولة في أديلايد، وكانت تحتاج إلى نتيجة إيجابية في ملبورن لتحقيق أول انتصار في سلسلة اختبارات على الأراضي الأسترالية منذ 1985-86.',
  '## الفرصة الضائعة',
  'وتُعد السلسلة من أربعة اختبارات، ما يعني أن الفرصة ما زالت قائمة لكنها أصبحت أصعب مع تعادل ملبورن.'],
 'assets/img/stadium2.jpg','الجزيرة',
 'https://www.aljazeera.com/sports/2026/12/30/new-zealand-australia-third-test-drawn-rain-melbourne-cricket',
 tags=['كريكيت','نيوزيلندا','رياضة']))
new.append(art('odd-chinese-robot-hotel-tasks-dec30','odd',
 'يرتّب الأسرّة ويحضّر الفطور.. روبوت صيني يظهر في «جيتكس» دبي',
 'شركة «يونيكس إيه آي» عرضت روبوتًا مصممًا لأداء مهام يومية في الفنادق والمنازل، من جمع الملابس إلى إعداد القهوة.',
 ['عرضت شركة «يونيكس إيه آي» الصينية خلال معرض «جيتكس جلوبال 2026» في دبي روبوتًا مصممًا لأداء المهام اليومية في الفنادق والمنازل، بحسب CNN بالعربية.',
  'ويستطيع الروبوت ترتيب الأسرّة وجمع الملابس وإعداد القهوة ووجبات الإفطار، في عرض يوضح اتجاهاً متزايدًا نحو أتمتة قطاع الضيافة.',
  '## مستقبل الفنادق',
  'وقالت الشركة في مقابلة مع CNN بالعربية إنها ترى مستقبلًا واسعًا للروبوتات في قطاع الضيافة، مع نقص العمالة وارتفاع التكاليف التشغيلية في عدد من الأسواق.'],
 'assets/img/new-market.jpg','CNN بالعربية',
 'https://arabic.cnn.com/science-and-health/video/2026/12/30/v207608-robot-makes-beds-and-prepares-breakfast-gitex-global-2026-dubai',
 tags=['روبوتات','تقنية','طرايف']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-iraq-escalation-hezbollah-brigades-dec28':
        a['date']=DATE
        a['body']=a['body']+['## تهدئة',
          'وفي تطور لاحق، أكدت كتائب حزب الله العراقية، الأربعاء، التزامها باتفاق أبرمته مع الحكومة في سبتمبر/أيلول الماضي بشأن تنظيم سلاح الفصائل، وقالت إن لقاء أمينها العام أبو حسين الحميداوي برئيس الوزراء علي الزيدي، برعاية هادي العامري، «أحبط محاولات إثارة الفتنة»، بحسب بي بي سي عربي.']
    if a['id']=='world-yemen-mokha-raid-taiz-battles-dec29':
        a['date']=DATE
        a['body']=a['body']+['## تصعيد على الطاقة',
          'وفي تصعيد جديد، أعلن الحوثيون الأربعاء شن أربع عمليات عسكرية ضد السعودية، بينها ثلاث ضد منشآت للطاقة واستهداف مطار أبها، فيما أفادت هيئة بحرية بريطانية باستهداف ناقلة في مصفاة جازان بـ«مقذوف مجهول».',
          'وردّ الحوثيون أيضًا على تدوينات للسفارة الأمريكية حول تعز، في تبادل إعلامي متصاعد بين الطرفين.']
    if a['id']=='world-unsc-cuba-session-guterres-dec29':
        a['date']=DATE
        a['body']=a['body']+['## محادثات؟',
          'وفي تطور لاحق، قال ترامب إن وزير خارجيته ماركو روبيو يجري محادثات يومية مع قادة كوبا، بينما نفت هافانا إجراء أي محادثات ورفضت مزاعم تطوير أسلحة هجومية، بحسب الجزيرة.']
for a in d['articles']:
    if a['id']!='economy-jazan-refinery-vessel-hit-dec30': a['featured']=False

d['breaking_ticker']=['استهداف ناقلة في مصفاة جازان بـ«مقذوف مجهول»','الحوثيون يعلنون 4 عمليات ضد السعودية','ترامب: روبيو يتحدث مع قادة كوبا يوميًا وهافانا تنفي','41 قتيلًا في انقلاب شاحنة بنيجيريا']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks30m.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'30 ديسمبر 2026 | آخر مراجعة 9:00 ص',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'29 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.7494,'sell':53.8494},
   {'code':'EUR','name':'اليورو','buy':57.3077,'sell':57.5651},
   {'code':'SAR','name':'الريال السعودي','buy':14.3217,'sell':14.3579},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.6333,'sell':14.6625},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':68.6219,'sell':68.9758}],
 'gold_rates':[{'label':'عيار 24','price':6383},{'label':'عيار 21','price':5585},{'label':'عيار 18','price':4787},{'label':'الجنيه الذهب','price':44680}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك.',
   'updated_date':'30/12/2026','updated_time':'09:03',
   'buy_min':min(buys),'buy_max':max(buys),'sell_min':min(sells),'sell_max':max(sells),
   'typical':{'buy':pair[0],'sell':pair[1],'banks':num},'banks_count':len(banks),
   'banks':[{'name':n,'buy':b,'sell':s,'time':t} for n,b,s,t in banks]}}
json.dump(prices,open('data/prices.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('prices:',min(buys),max(buys),min(sells),max(sells),pair,num,'banks',len(banks))

feed=subprocess.run(['curl','-s','--max-time','25','-A','Mozilla/5.0','https://www.youtube.com/feeds/videos.xml?channel_id=UCfiwzLy-8yKzIbsmZTzxDgw'],capture_output=True,text=True).stdout
cands=[]
for m in re.finditer(r'<entry>.*?</entry>',feed,re.S):
    e=m.group(0); vid=re.search(r'<yt:videoId>(.*?)</yt:videoId>',e); ti=re.search(r'<title>(.*?)</title>',e)
    if vid and ti: cands.append((vid.group(1),re.sub('<[^>]+>','',ti.group(1))))
items=[]
for vid,title in cands[:8]:
    url='https://www.youtube.com/watch?v='+vid
    oe=subprocess.run(['curl','-s','--max-time','15','-A','Mozilla/5.0','https://www.youtube.com/oembed?url=%s&format=json'%url],capture_output=True,text=True).stdout
    th=subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}','--max-time','15','-A','Mozilla/5.0','https://i.ytimg.com/vi/%s/hqdefault.jpg'%vid],capture_output=True,text=True).stdout.strip()
    ok=('"title"' in oe) and th=='200'
    print('video',vid,th,'OK' if ok else 'FAIL',title[:44])
    if ok and len(items)<4: items.append({'title':title,'source':'الجزيرة','url':url,'thumb':'https://i.ytimg.com/vi/%s/hqdefault.jpg'%vid})
old=json.load(open('data/videos.json',encoding='utf-8')).get('items',[])
if len(items)<3:
    have={i['url'] for i in items}
    for o in old:
        if o['url'] not in have and len(items)<4: items.append(o)
json.dump({'updated':DATE,'note':'فيديوهات من قنوات المصدر، بنعرضها كلينك مع اسم القناة. مفيش تحميل ولا إعادة رفع لأي فيديو مش بتاعنا.','items':items},
          open('data/videos.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('videos:',len(items))
