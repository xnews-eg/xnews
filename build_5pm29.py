# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-29T17:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-yemen-mokha-raid-taiz-battles-dec29','world',
 'معارك عنيفة في تعز.. والحوثيون يقولون إن غارة «سعودية» على المخا أوقعت 28 قتيلًا',
 'وزارة صحة الحوثيين أعلنت ارتفاع الحصيلة إلى 28 قتيلًا و12 مصابًا في المخا، فيما نفت الحكومة اليمنية استهداف مدنيين، وقوات الحكومة تنفذ عشرات الغارات في تعز.',
 ['أعلنت وزارة الصحة التابعة لجماعة أنصار الله الحوثية، الثلاثاء، ارتفاع حصيلة القتلى إلى 28 شخصًا و12 مصابًا إثر ما قالت إنها «غارة جوية سعودية» على مدينة المخا الساحلية المطلة على البحر الأحمر، بحسب بي بي سي عربي.',
  'ونفت الحكومة اليمنية المدعومة من الرياض استهداف مدنيين في المخا، مؤكدة أن الضربات استهدفت أهدافًا عسكرية للحوثيين.',
  '## عشرات الغارات في تعز',
  'وفي تعز، أعلنت القوات الحكومية تنفيذ عشرات الغارات الجوية على مواقع الحوثيين، مع معارك عنيفة في المدينة وجبل صبر، بعد يوم من إعلان الحكومة تقدمًا في تعز ولحج.',
  'وجدد الحوثيون تحذيراتهم لشركات الطيران والمسافرين من استخدام المجال الجوي السعودي، مؤكدين استثناء أجواء مكة والمدينة، وأعلنوا استهداف منشآت عسكرية ومنشآت للطاقة في المملكة.'],
 'assets/img/new-heli.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/c51kkj829p1ro',
 featured=True,breaking=True,tags=['اليمن','تعز','الحوثيون']))
new.append(art('world-iraq-nujaba-brigade-decoupling-dec29','world',
 'العراق: الزيدي يأمر بفك ارتباط لواء في الحشد الشعبي بحركة «النجباء»',
 'القرار يدمج عناصر اللواء الثاني عشر في هيئة الحشد الرسمية، ويأتي بعد أسبوعين من إجراء مماثل طال كتائب حزب الله، وسط ضغوط أمريكية على بغداد.',
 ['وجّه رئيس الوزراء العراقي علي الزيدي بفك ارتباط اللواء الثاني عشر في الحشد الشعبي بقيادة حركة «النجباء»، ودمج عناصره في هيئة الحشد الشعبي الرسمية، بحسب بي بي سي عربي.',
  'وجاء في وثيقة مؤرخة في 28 ديسمبر/كانون الأول صادرة عن المكتب العسكري للزيدي أنه «استكمالًا لإجراءات فك الارتباط من الفصائل المسلحة» وجّه رئيس الوزراء بذلك، بحسب وكالة الأنباء العراقية.',
  '## ضغوط أمريكية',
  'ويأتي القرار بعد أسبوعين من إجراء مماثل طال كتائب حزب الله وأثار توترات واسعة في العراق، وسط ضغوط أمريكية متزايدة على بغداد للحد من النفوذ الإيراني وكبح الجماعات المسلحة المدعومة من طهران.',
  'وكانت «النجباء» رفضت التخلي عن سلاحها، بعدما تعهد الزيدي بنزع سلاح الفصائل التي تعمل خارج إطار القوات النظامية.'],
 'assets/img/baghdad.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/cr788ez1n96no',
 tags=['العراق','الحشد الشعبي','النجباء']))
new.append(art('world-cuba-strike-protests-worldwide-dec29','world',
 'إحراق العلم الأمريكي في فرنسا.. احتجاجات حول العالم على ضربات كوبا',
 'مظاهرات في عدة دول رفضًا للضربات الأمريكية، بينما دانت الصين الهجوم ودعت إلى اجتماع مجلس الأمن الذي ينعقد اليوم.',
 ['اندلعت احتجاجات في أنحاء مختلفة من العالم ردًا على الضربات الأمريكية على كوبا، وشوهد محتجون في فرنسا وهم يحرقون العلم الأمريكي، بحسب CNN بالعربية.',
  'وتأتي الاحتجاجات قبل ساعات من اجتماع طارئ لمجلس الأمن الدولي عند الساعة 15:00 بتوقيت غرينتش، بطلب روسي صيني، لبحث الضربات.',
  '## إدانة صينية',
  'وأدانت الصين الضربات الأمريكية على كوبا ودعت إلى عقد اجتماع مجلس الأمن، فيما كانت بريطانيا أعلنت في وقت سابق أنها لا تستطيع دعم الهجوم لعدم رؤيتها أدلة تبرره.'],
 'assets/img/parliament.jpg','CNN بالعربية',
 'https://arabic.cnn.com/world/video/2026/12/29/v207847-protests-against-us-strikes-on-cuba-flare-up-around-the-world',
 tags=['كوبا','احتجاجات','أمريكا']))
new.append(art('world-israel-bennett-qatar-enemy-state-bill-dec29','world',
 'بينيت يقدم مشروع قانون لاعتبار قطر «دولة عدو»',
 'رئيس الوزراء الإسرائيلي الأسبق اتهم الدوحة بشن حملة دعاية عالمية ضد إسرائيل من دون تقديم أدلة، في خطوة قد تزيد التوتر مع الوسيط الرئيسي في غزة.',
 ['قدّم رئيس الوزراء الإسرائيلي الأسبق نفتالي بينيت مشروع قانون لاعتبار قطر «دولة عدو»، واتهم الدوحة بشن حملة دعاية عالمية ضد إسرائيل من دون تقديم أدلة، بحسب الجزيرة.',
  'وتأتي الخطوة في وقت تلعب فيه قطر دور الوسيط الرئيسي في ملف غزة وتمويل المساعدات، ما يجعل التصعيد معها حساسًا داخل إسرائيل وخارجها.',
  '## خلفية سياسية',
  'ويأتي مشروع القانون في سياق المنافسة السياسية الداخلية في إسرائيل قبل الانتخابات، حيث يسعى بينيت إلى تقديم نفسه بديلًا أكثر تشددًا في السياسة الخارجية.'],
 'assets/img/doha.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/29/israeli-former-pm-bennett-submits-bill-to-designate-qatar-as-enemy-state',
 tags=['إسرائيل','قطر','سياسة']))
new.append(art('world-kashmir-avalanche-four-soldiers-dec29','world',
 'انهيار ثلجي يقتل 4 جنود في كشمير الخاضعة للهند',
 'الجيش الهندي قال إن الجنود قتلوا أثناء أداء واجب عملياتي في منطقة كوبوارا، مع تعطل النقل الجوي والطرق بسبب الثلوج في سريناغار.',
 ['قتل أربعة جنود هنود في انهيار ثلجي أثناء أداء واجب عملياتي في منطقة كوبوارا بكشمير الخاضعة للهند، بحسب الجيش نقلًا عن الجزيرة.',
  'وتأتي الحادثة مع موجة ثلوج كثيفة عطّلت النقل الجوي والطرق في سريناغار والمناطق المحيطة، وأغلقت طرقًا رئيسية في الإقليم.',
  '## مخاطر متكررة',
  'وتشهد مناطق كشمير الجبلية انهيارات ثلجية متكررة في الشتاء، وغالبًا ما تكون الوحدات العسكرية المتمركزة في المرتفعات الأكثر عرضة لها.'],
 'assets/img/rain.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/29/avalanche-kills-four-soldiers-in-indian-administered-kashmir',
 tags=['كشمير','الهند','كوارث']))
new.append(art('economy-lebanon-second-airport-optimism-dec29','economy',
 'مطار لبنان الثاني يفتح أبوابه.. تفاؤل بإنعاش اقتصادي للشمال',
 'مطار رينيه معوض الدولي في القليعات بدأ رحلاته التجارية، وسكان المنطقة يأملون في حركة سياحية واستثمارية تعيد الحياة إلى منطقة مهمشة.',
 ['بدأ مطار رينيه معوض الدولي في القليعات شمال لبنان رحلاته التجارية، وسط آمال بأن يسهم في إنعاش اقتصادي لمنطقة كانت مهمشة، بحسب الجزيرة.',
  'ويقول سكان إن المطار قد يفتح الباب أمام حركة سياحية واستثمارية في الشمال، ويخفف الضغط عن مطار بيروت الدولي.',
  '## تحديات',
  'لكن المطار يواجه تحديات تتعلق بعدد الرحلات وشركات الطيران المشغلة، في بلد يعاني أزمة اقتصادية طويلة وتدهور البنية التحتية.'],
 'assets/img/airport-board.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/29/lebanons-second-airport-brings-optimism-over-potential-economic-boost',
 tags=['لبنان','مطار','اقتصاد']))
new.append(art('sports-south-africa-beat-england-191-runs-dec29','sports',
 'جنوب أفريقيا تهزم إنجلترا بـ191 جولة وتعادل سلسلة الاختبارات',
 'نورتي ورابادا قادا الهدامين إلى الفوز في سنشريون، ليعود المنتخب الجنوب أفريقي إلى السلسلة قبل الاختبار الثالث.',
 ['فازت جنوب أفريقيا على إنجلترا بـ191 جولة في الاختبار الثاني بملعب سنشريون، لتعادل سلسلة الاختبارات، بحسب الجزيرة.',
  'وقاد ثنائي السرعة أنريش نورتي وكاجيسو رابادا المنتخب الجنوب أفريقي إلى الفوز في اليوم الرابع، بعد أداء قوي بالكرة.',
  '## السلسلة',
  'وتعادل المنتخبان 1-1 في السلسلة، على أن تُحسم في الاختبار الثالث، في مواجهة ينتظرها جمهور الكريكيت في جنوب أفريقيا.'],
 'assets/img/stadium2.jpg','الجزيرة',
 'https://www.aljazeera.com/sports/2026/12/29/south-africa-beat-england-by-191-runs-in-second-test-to-level-the-series',
 tags=['كريكيت','جنوب أفريقيا','رياضة']))
new.append(art('odd-oman-six-new-mushroom-species-dec29','odd',
 'قبعات بيضاء وأجسام مكسوّة بالزغب.. 6 أنواع جديدة من الفطريات في عُمان',
 'فريق من جامعة السلطان قابوس وثّق ستة أنواع لم تُسجل عالميًا من قبل، تنتمي إلى أربعة أجناس من الفصيلة الأغاريكية.',
 ['توصّل فريق بحثي من جامعة السلطان قابوس إلى اكتشاف ستة أنواع جديدة من فطريات عيش الغراب على مستوى العالم وتوصيفها، بحسب وكالة الأنباء العمانية نقلًا عن CNN بالعربية.',
  'وتنتمي الأنواع الستة إلى أربعة أجناس فطرية من الفصيلة الأغاريكية، بينها فطر «السير»، وتتميز بقبعات بيضاء وأجسام مكسوة بالزغب.',
  '## تنوع أحيائي',
  'ويأتي الاكتشاف في إطار جهود استكشاف التنوع الأحيائي الفطري في سلطنة عمان وتوثيقه، وهو مجال لم يُدرس فيه البلد على نطاق واسع.'],
 'assets/img/new-market.jpg','CNN بالعربية',
 'https://arabic.cnn.com/science-and-health/article/2026/12/29/discovery-six-new-mushroom-species-oman',
 tags=['عُمان','علوم','طرايف']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-yemen-taiz-lahij-advance-dec28':
        a['date']=DATE
        a['body']=a['body']+['## غارة على المخا',
          'ومساء الثلاثاء، أعلنت وزارة الصحة التابعة للحوثيين ارتفاع حصيلة القتلى إلى 28 شخصًا و12 مصابًا في ما وصفتها بـ«غارة جوية سعودية» على مدينة المخا الساحلية، فيما نفت الحكومة اليمنية استهداف مدنيين، بحسب بي بي سي عربي.',
          'وجدد الحوثيون تحذيرهم لشركات الطيران من استخدام المجال الجوي السعودي، مؤكدين استثناء أجواء مكة والمدينة.']
    if a['id']=='world-russia-strikes-ukraine-finland-missile-dec28':
        a['date']=DATE
        a['body']=a['body']+['## تشكيك في رواية «الخلل الفني»',
          'وفي تطور لاحق، شكك محللون في تصريح بوتين بأن دخول الصاروخ إلى الأجواء الفنلندية كان بسبب «خلل فني»، بحسب CNN بالعربية، فيما أعلنت السلطات الأوكرانية مقتل ثلاثة في هجمات روسية على زابوريجيا قبل عملية تبادل أسرى.']
    if a['id']=='world-unsc-emergency-cuba-meeting-dec29':
        a['date']=DATE
        a['body']=a['body']+['## إدانة صينية واحتجاجات',
          'وأدانت الصين الضربات الأمريكية على كوبا ودعت إلى اجتماع مجلس الأمن، فيما شهدت دول عدة بينها فرنسا احتجاجات رفضًا للهجوم، وأحرق بعض المحتجين العلم الأمريكي، بحسب CNN بالعربية.']
for a in d['articles']:
    if a['id']!='world-yemen-mokha-raid-taiz-battles-dec29': a['featured']=False

d['breaking_ticker']=['غارة على المخا: الحوثيون يعلنون 28 قتيلًا والحكومة تنفي','الزيدي يأمر بفك ارتباط لواء «النجباء» بالحشد','احتجاجات عالمية على ضربات كوبا وإدانة صينية','بينيت يقدم مشروع قانون لاعتبار قطر «دولة عدو»']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks29e.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'29 ديسمبر 2026 | آخر مراجعة 5:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري.','data_date':'29 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.7494,'sell':53.8494},
   {'code':'EUR','name':'اليورو','buy':57.3077,'sell':57.5651},
   {'code':'SAR','name':'الريال السعودي','buy':14.3217,'sell':14.3579},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.6333,'sell':14.6625},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':68.6219,'sell':68.9758}],
 'gold_rates':[{'label':'عيار 24','price':6389},{'label':'عيار 21','price':5590},{'label':'عيار 18','price':4791},{'label':'الجنيه الذهب','price':44720}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك.',
   'updated_date':'29/12/2026','updated_time':'16:18',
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
