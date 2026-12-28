# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-28T13:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-cuba-strike-reactions-dec28','world',
 'روبيو: ضربة كوبا استهدفت «برنامج مسيّرات خطير».. وهافانا تتحدث عن «الوطن أو الموت»',
 'وزير الخارجية الأمريكي قال إن الضربة استهدفت برنامجًا للمسيّرات وصفه بأنه تهديد للأمن القومي، فيما اتهم مسؤولون كوبيون واشنطن بانتهاك القانون الدولي، وروسيا أدانت الضربة.',
 ['قال وزير الخارجية الأمريكي ماركو روبيو إن الضربة الأمريكية على كوبا استهدفت «برنامج مسيّرات خطير» وصفه بأنه «تهديد للأمن القومي»، بحسب CNN بالعربية.',
  'وردّ مسؤولون كوبيون بعبارة «الوطن أو الموت»، واتهموا واشنطن بانتهاك القانون الدولي، فيما نقلت CNN عن سيدة كوبية في هافانا قولها إن «الانفجارات أيقظتنا».',
  '## إدانات دولية',
  'وأدانت روسيا الضربة ووصفتها بأنها «غير مبررة»، في وقت تتابع فيه الصين وإيران الموقف، بحسب الجزيرة.',
  'وقال سفير كوبا لدى قطر إن بلاده «لا تهدد أمريكا ومن حقها الدفاع عن نفسها»، في أول تعليق دبلوماسي كوبي على الضربة.',
  'وتأتي الضربة بعد أسابيع من التصعيد الأمريكي ضد هافانا، شمل تعزيزًا عسكريًا قرب الجزيرة وتحذيرات من أعضاء في الكونغرس من أي عمل عسكري دون تفويض.'],
 'assets/img/new-havana.jpg','CNN بالعربية',
 'https://arabic.cnn.com/world/article/2026/12/28/strike-o-cuba-targeted-dangerous-drone-program-rubio',
 featured=True,breaking=True,tags=['كوبا','أمريكا','ضربة']))
new.append(art('egypt-fm-damascus-visit-dec28','egypt',
 'عبد العاطي في دمشق.. أول زيارة لوزير خارجية مصري بعد سقوط الأسد',
 'وزير الخارجية بدر عبد العاطي وصل دمشق على رأس وفد، وكان في استقباله نظيره السوري أسعد الشيباني في مطار دمشق الدولي، في محطة جديدة لإعادة بناء العلاقات.',
 ['وصل إلى دمشق، الاثنين، وفد مصري يرأسه وزير الخارجية والتعاون الدولي بدر عبد العاطي، في زيارة هي الأولى من نوعها إلى العاصمة السورية بعد سقوط نظام الأسد، بحسب الجزيرة.',
  'وكان في استقبال الوفد الوزاري المصري، الذي ضم أيضًا مسؤولين آخرين، نظيره السوري أسعد الشيباني في مطار دمشق الدولي.',
  '## مسار العلاقات',
  'وتمثل الزيارة محطة جديدة في مسار إعادة بناء العلاقات بين البلدين، بعد سنوات من القطيعة وعودة الاتصالات تدريجيًا منذ التغيير في سوريا.',
  'ولم تُعلن حتى الآن تفاصيل جدول الأعمال أو الاتفاقيات المرتقبة، في وقت تتزايد فيه المباحثات الإقليمية حول إعادة الإعمار ودور الشركات العربية في سوريا.'],
 'assets/img/damascus.jpg','الجزيرة نت',
 'https://www.aljazeera.net/news/2026/12/28/%d9%88%d9%81%d8%af-%d9%85%d8%b5%d8%b1%d9%8a-%d8%a8%d8%b1%d8%a6%d8%a7%d8%b3%d8%a9-%d9%88%d8%b2%d9%8a%d8%b1-%d8%a7%d9%84%d8%ae%d8%a7%d8%b1%d8%ac%d9%8a%d8%a9-%d9%8a%d8%b5%d9%84-%d8%af%d9%85%d8%b4%d9%82?traffic_source=rss',
 tags=['مصر','سوريا','دبلوماسية']))
new.append(art('economy-yemen-shipping-attacks-cost-dec28','economy',
 'هجمات الحوثيين على الملاحة.. فاتورة يدفعها اليمنيون في الغذاء والوقود',
 'دراسة ترصد ارتفاع تكاليف استيراد السلع الأساسية وتراجع واردات الوقود وتفاقم أزمة الأمن الغذائي في بلد يستورد نحو 90% من احتياجاته الغذائية.',
 ['لم تقتصر التداعيات الاقتصادية لهجمات الحوثيين على الملاحة في البحر الأحمر على حركة التجارة الدولية، بل امتدت إلى الداخل اليمني، حيث ارتفعت تكاليف استيراد السلع الأساسية وتراجعت واردات الوقود وتفاقمت أزمة الأمن الغذائي، بحسب الجزيرة.',
  'ووفق دراسة أوردتها الجزيرة، فإن اليمن الذي يعتمد على الخارج في تأمين نحو 90% من احتياجاته الغذائية، يدفع فاتورة مضاعفة بسبب ارتفاع كلفة الشحن والتأمين وتحويل مسارات السفن.',
  '## أسعار وأجور',
  'ويرصد التقرير تراجع قدرة المستهلك اليمني على الشراء مع تدهور العملة وتراجع التحويلات، ما دفع أسرًا إلى تقليص مشترياتها وتغيير أنماط غذائها.',
  'ويأتي ذلك في وقت تتواصل فيه الهجمات على الملاحة والمواجهات العسكرية، مع تحذيرات من تفاقم الأزمة الإنسانية في واحدة من أفقر دول المنطقة.'],
 'assets/img/hormuz.jpg','الجزيرة نت',
 'https://www.aljazeera.net/politics/2026/12/28/%d8%ad%d8%b1%d8%a8-%d8%a7%d9%84%d8%ad%d9%88%d8%ab%d9%8a%d9%8a%d9%86-%d8%b9%d9%84%d9%89-%d8%a7%d9%84%d9%85%d9%84%d8%a7%d8%ad%d8%a9-%d9%81%d8%a7%d8%aa%d9%88%d8%b1%d8%a9?traffic_source=rss',
 tags=['اليمن','ملاحة','اقتصاد']))
new.append(art('world-indonesia-landslide-caught-camera-dec28','world',
 'كاميرات مراقبة توثق لحظة انهيار أرضي مفاجئ في إندونيسيا',
 'مشاهد من كاميرات المراقبة أظهرت لحظة انزلاق كتلة من التربة على منحدر في إندونيسيا، في وقت تتكرر فيه الانهيارات الأرضية خلال موسم الأمطار.',
 ['وثّقت كاميرات المراقبة لحظة انهيار أرضي مفاجئ في إندونيسيا، حيث انزلقت كتلة كبيرة من التربة على منحدر قريب من مبانٍ، بحسب CNN بالعربية.',
  'وتظهر المشاهد فرار المارة وتحول الطريق إلى مسار طيني في ثوانٍ، وهو مشهد يتكرر في البلاد خلال موسم الأمطار الغزيرة.',
  '## موسم الأمطار',
  'وتشهد إندونيسيا انهيارات أرضية وفيضانات متكررة بسبب تضاريسها الجبلية وقطع الأشجار، ما يجعل المنحدرات عرضة للانزلاق عند هطول أمطار غزيرة.',
  'ولم تُعلن السلطات حتى الآن حصيلة للضحايا أو الأضرار في الحادث الذي وثقه الفيديو.'],
 'assets/img/new-quake.jpg','CNN بالعربية',
 'https://arabic.cnn.com/miscellaneous/video/2026/12/28/v207765-video-captures-landslide-in-indonesia-vrtc',
 tags=['إندونيسيا','انهيار أرضي','كوارث']))
new.append(art('odd-turkey-womens-cup-flares-fire-dec28','odd',
 'ألعاب نارية تشعل أرضية ملعب في نهائي كأس تركيا لكرة السلة للسيدات',
 'مشاهد أظهرت اشتعال النيران في أرضية الملعب بسبب الشماريخ التي أطلقها المشجعون خلال نهائي الكأس، ما أدى إلى توقف اللعب.',
 ['اشتعلت النيران في أرضية ملعب كرة سلة خلال نهائي كأس تركيا للسيدات، بعد إطلاق المشجعين شماريخ نارية، بحسب الجزيرة.',
  'وأظهرت مشاهد تصاعد الدخان واندلاع النيران على الأرضية، في مشهد أربك المباراة وأجبر المسؤولين على التدخل.',
  '## عقوبات متوقعة',
  'وتتجه الأنظار إلى إجراءات الاتحاد التركي لكرة السلة بشأن الحادث، وسط مطالبات بتشديد إجراءات السلامة في الملاعب.',
  'ولم تُعلن حتى الآن تفاصيل عن الأضرار أو عدد المصابين، كما لم تصدر تصريحات رسمية عن نتائج المباراة بعد الحادث.'],
 'assets/img/stadium2.jpg','الجزيرة نت',
 'https://www.aljazeera.com/video/newsfeed/2026/12/28/basketball-court-set-on-fire-by-flares-during-turkish-womens-cup-final?traffic_source=rss',
 tags=['تركيا','كرة سلة','طرايف']))
new.append(art('odd-museum-dinosaur-sleepover-dec28','odd',
 'لماذا يبيت 200 طفل على أرضية متحف أمريكي بين الديناصورات؟',
 'متحف للتاريخ الطبيعي في الولايات المتحدة يستضيف ليلة مبيت للأطفال بين هياكل الديناصورات، في تقليد يجذب العائلات خلال العطلات.',
 ['يستضيف متحف للتاريخ الطبيعي في الولايات المتحدة ليلة مبيت يشارك فيها نحو 200 طفل ينامون على أرضية المتحف بين هياكل الديناصورات، بحسب CNN بالعربية.',
  'ويشمل البرنامج جولات ليلية وورشًا تعليمية وأنشطة تفاعلية قبل النوم، في تقليد يجذب العائلات خلال العطلات المدرسية.',
  '## تجربة تعليمية',
  'ويقول القائمون على المتحف إن الفكرة تهدف إلى جعل العلوم أقرب للأطفال عبر تجربة مباشرة، بدل الاكتفاء بالمشاهدة النهارية.',
  'وتُقام مثل هذه الليالي في عدد من المتاحف الأمريكية، وتُباع تذاكرها عادة بسرعة قبل نهاية العام.'],
 'assets/img/new-zoo.jpg','CNN بالعربية',
 'https://arabic.cnn.com/travel/video/2026/12/28/v207779-night-at-the-museum-natural-history-digvid-ftrs',
 tags=['أمريكا','متاحف','طرايف']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-us-strike-cuba-havana-dec28':
        a['date']=DATE
        a['body']=a['body']+['## ردود الفعل',
          'وبعد الضربة، قال مسؤولون كوبيون إن هافانا تطالب بـ«احترام سيادتها»، واتهموا واشنطن بانتهاك القانون الدولي، فيما توعدت واشنطن بهجوم «أشد بكثير» إذا ردّت كوبا، بحسب بي بي سي عربي.',
          'وأدانت روسيا الضربة ووصفتها بأنها «غير مبررة»، في وقت تتزايد فيه التحذيرات من تصعيد إقليمي أوسع.']
    if a['id']=='world-trump-taiwan-part-of-china-dec28':
        a['date']=DATE
        a['body']=a['body']+['## «تصريحات خاطئة»',
          'وردّت تايوان، الاثنين، بأنها «ليست تابعة لبكين»، ورفضت ما وصفته بـ«تصريحات خاطئة»، بعد منشور ترمب الذي قال فيه إن «كل الرقائق تقريبًا تُصنع في الصين (تايوان!)»، بحسب الجزيرة.',
          'وجاء المنشور في سياق انتقاد ترمب لقانون جديد لضبط الصادرات أقره الكونغرس الأحد ويؤثر على الرقائق المتقدمة ومعدات تصنيعها.']
    if a['id']=='world-bangladesh-alert-hasina-return-dec25':
        a['date']=DATE
        a['body']=a['body']+['## منعت من الدخول',
          'ومنعت السلطات في بنغلاديش الشيخة حسينة من دخول البلاد، بعدما تحدت حكم الإعدام الصادر بحقها وأكدت أنها قررت العودة سعيًا لما وصفته بـ«إعادة الديمقراطية»، بحسب بي بي سي عربي.',
          'وكانت حسينة (79 عامًا) وصلت صباح الاثنين إلى معبر حدودي بين الهند وبنغلاديش، قبل أن تُمنع من العبور.']
    if a['id']=='world-serbia-presidential-election-dec27':
        a['date']=DATE
        a['body']=a['body']+['## نسبة الفوز',
          'وحصل رادومير سايتشيتش، الأستاذ الجامعي المدعوم من الحركة الطلابية، على 84.7% من الأصوات بحسب لجنة الانتخابات، لينهي أكثر من عقد من حكم الزعيم القومي ألكسندر فوتشيتش، في ما وصفته الجزيرة بـ«زلزال سياسي».']

for a in d['articles']:
    if a['id']!='world-cuba-strike-reactions-dec28': a['featured']=False

d['breaking_ticker']=['روبيو: ضربة كوبا استهدفت «برنامج مسيّرات خطير»','عبد العاطي في دمشق في أول زيارة لوزير خارجية مصري','حسينة تُمنع من دخول بنغلاديش عند المعبر الحدودي','صربيا: فوز مرشح الطلاب بـ84.7%']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks28p.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'28 ديسمبر 2026 | آخر مراجعة 1:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'27 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.8319,'sell':53.9319},
   {'code':'EUR','name':'اليورو','buy':57.5840,'sell':57.7503},
   {'code':'SAR','name':'الريال السعودي','buy':14.3437,'sell':14.3734},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.6561,'sell':14.6837},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':68.7488,'sell':69.0275}],
 'gold_rates':[{'label':'عيار 24','price':6434},{'label':'عيار 21','price':5630},{'label':'عيار 18','price':4826},{'label':'الجنيه الذهب','price':45040}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك.',
   'updated_date':'28/12/2026','updated_time':'12:38',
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
    print('video',vid,th,'OK' if ok else 'FAIL',title[:46])
    if ok and len(items)<4: items.append({'title':title,'source':'الجزيرة','url':url,'thumb':'https://i.ytimg.com/vi/%s/hqdefault.jpg'%vid})
old=json.load(open('data/videos.json',encoding='utf-8')).get('items',[])
if len(items)<3:
    have={i['url'] for i in items}
    for o in old:
        if o['url'] not in have and len(items)<4: items.append(o)
json.dump({'updated':DATE,'note':'فيديوهات من قنوات المصدر، بنعرضها كلينك مع اسم القناة. مفيش تحميل ولا إعادة رفع لأي فيديو مش بتاعنا.','items':items},
          open('data/videos.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('videos:',len(items))
