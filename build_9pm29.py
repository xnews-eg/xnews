# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-29T21:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-unsc-cuba-session-guterres-dec29','world',
 'غوتيريش يدين ضربات كوبا في مجلس الأمن: «قوة القانون لا قانون القوة»',
 'الأمين العام للأمم المتحدة وصف الضربة بأنها «انتهاك للقانون الدولي»، في جلسة طارئة تبادلت فيها الوفود الاتهامات، وواشنطن دافعت عن العملية.',
 ['افتتح الأمين العام للأمم المتحدة أنطونيو غوتيريش جلسة مجلس الأمن الطارئة، الثلاثاء، بإدانة الضربة الأمريكية على كوبا ووصفها بأنها «انتهاك للقانون الدولي»، بحسب الجزيرة.',
  'وأيد ممثلو عدد من الدول دائمة العضوية، بينها الصين وروسيا وفرنسا، هذا الموقف، فيما دافع السفير الأمريكي لدى الأمم المتحدة مايك والتز عن الضربة، مدعومًا من مندوب كولومبيا.',
  '## «قوة القانون»',
  'وقال غوتيريش في الجلسة إنه «يجب أن تسود قوة القانون لا قانون القوة»، بحسب CNN بالعربية، فيما دعا خبير في الجلسة إلى «التصويت على قرار يطالب بوقف فوري للهجمات الأمريكية والحصار على الوقود والعقوبات الأحادية».',
  'وفي تطور موازٍ، أصدرت البرازيل وكندا والمكسيك إدانة مشتركة للهجوم، وقعها وزراء خارجية الدول الثلاث، في إشارة إلى تنسيق متزايد بين حكومات المنطقة.'],
 'assets/img/parliament.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/29/un-security-council-members-spar-over-us-strike-on-cuba-international-law',
 featured=True,breaking=True,tags=['كوبا','مجلس الأمن','أمريكا']))
new.append(art('egypt-bahrain-king-visit-sisi-security-dec29','egypt',
 'ملك البحرين يزور مصر.. والسيسي: الأمن القومي العربي «وحدة واحدة لا تتجزأ»',
 'الملك حمد بن عيسى ثمّن الموقف المصري، في زيارة تأتي وسط تصعيد إقليمي بعد الضربات الأمريكية على كوبا والتوتر في البحر الأحمر.',
 ['أكد الرئيس المصري عبدالفتاح السيسي أن بلاده «تعتبر الأمن القومي العربي وحدة واحدة لا تتجزأ»، وهو ما ثمّنه العاهل البحريني الملك حمد بن عيسى آل خليفة خلال زيارته إلى مصر، بحسب CNN بالعربية.',
  'وتأتي الزيارة في وقت يشهد فيه الإقليم تصعيدًا متعدد الجبهات، من الضربات الأمريكية على كوبا إلى هجمات الحوثيين على الملاحة في البحر الأحمر واستهداف مدن سعودية.',
  '## تنسيق عربي',
  'وتسعى القاهرة والمنامة إلى تنسيق المواقف قبل استحقاقات إقليمية مقبلة، في وقت تتزايد فيه المطالب العربية بموقف موحد تجاه التطورات في المنطقة.'],
 'assets/img/cairo.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2026/12/29/the-king-of-bahrain-sisi-of-egypt-and-arab-national-security',
 tags=['مصر','البحرين','دبلوماسية']))
new.append(art('world-trump-iran-nearing-resolution-dec29','world',
 'ترامب: نقترب من «حسم» الموقف مع إيران.. ولولا الديمقراطيون لانتهت الحرب',
 'الرئيس الأمريكي كتب أن الجيش الإيراني «تلاشى» واقتصادها «انهار»، وقال إن طهران تسعى لاتفاق وصفه بأنه سيكون «تاريخيًا».',
 ['قال الرئيس الأمريكي دونالد ترامب إن الولايات المتحدة أوشكت على «حسم» الموقف مع إيران، وإن الخلاف بين الديمقراطيين والجمهوريين يحول دون إبرام اتفاق مع طهران، بحسب CNN بالعربية.',
  'وكتب ترامب على «تروث سوشيال» الثلاثاء: «نحن نقف الآن على أعتاب حسم الموقف مع إيران؛ فجيشهم تلاشى، واقتصادهم انهار، ونفطهم فُقد، وأموالهم تبددت، وروحهم المعنوية تلاشت».',
  '## «اتفاق تاريخي»',
  'وأضاف أن إيران «تسعى بشدة للتوصل إلى اتفاق، وهو اتفاق سيكون تاريخيًا للولايات المتحدة وللعالم بأسره»، في وقت أقرت فيه طهران الأسبوع الماضي بتلقيها رسالة أمريكية عبر وسطاء.',
  'وتأتي التصريحات بعد جلسة مجلس الأمن حول كوبا، في وقت تتزايد فيه المخاوف من فتح جبهة جديدة في المنطقة.'],
 'assets/img/tehran-skyline.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2026/12/29/trump-iran-war-democrats-republicans',
 tags=['إيران','أمريكا','ترامب']))
new.append(art('world-sudan-rsf-prison-69-dead-dec29','world',
 '69 قتيلًا في سجن تابع لقوات الدعم السريع خلال أسبوع',
 'منظمة أطباء قالت إن الوفيات وقعت في سجن تديره القوات في دارفور، في وقت تتواصل فيه الحرب وتصاعد التوتر على الحدود مع إثيوبيا.',
 ['أعلنت منظمة أطباء مقتل 69 شخصًا على الأقل خلال أسبوع في سجن تديره قوات الدعم السريع في السودان، بحسب الجزيرة.',
  'وتأتي الحصيلة في وقت تتواصل فيه الحرب بين الجيش وقوات الدعم السريع، مع تقارير عن أوضاع إنسانية كارثية في مناطق سيطرة الطرفين.',
  '## أزمة متشابكة',
  'ويتزامن ذلك مع تصاعد التوتر على الحدود مع إثيوبيا، حيث نزح آلاف من ولاية القضارف خلال الأيام الماضية، وحذّرت الأمم المتحدة من «عواقب مدمرة» إذا لم يتوقف القتال.'],
 'assets/img/sudan.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/29/at-least-69-die-in-sudans-rsf-run-prison-in-a-week-doctors-group-says',
 tags=['السودان','الدعم السريع','حقوق']))
new.append(art('economy-tesla-door-handle-probe-expanded-dec29','economy',
 'واشنطن توسّع تحقيق مقابض أبواب تسلا ليشمل معظم سياراتها',
 'الوكالة الأمريكية تحقق في المقابض الإلكترونية لما يقرب من 3.7 مليون سيارة تسلا، بعد حوادث احتجاز داخل المركبات.',
 ['وسّعت الوكالة الأمريكية لسلامة المرور تحقيقها في مقابض الأبواب الإلكترونية في سيارات تسلا ليشمل ما يقرب من 3.7 مليون سيارة، أي معظم سيارات الشركة على الطرق الأمريكية، بحسب الجزيرة.',
  'ويركز التحقيق على احتمال تعطل المقابض الإلكترونية واحتجاز من في الداخل، خاصة في حالات الحوادث أو انقطاع الكهرباء.',
  '## مخاوف سلامة',
  'وتأتي الخطوة بعد تقارير عن حوادث تعذّر فيها على ركاب فتح الأبواب، ما يضع الشركة أمام ضغوط تنظيمية جديدة في سوقها الرئيسي.'],
 'assets/img/dollars.jpg','الجزيرة',
 'https://www.aljazeera.com/economy/2026/12/29/us-expands-tesla-door-handle-probe-to-almost-all-vehicles-in-the-country',
 tags=['تسلا','سيارات','اقتصاد']))
new.append(art('sports-fofana-apologises-chelsea-fans-dec29','sports',
 'بعد شهر من الغضب.. فوفانا يطلب الصفح من جماهير تشيلسي',
 'المدافع الفرنسي اعتذر عن مقابلة أجراها دون إذن النادي وبدت ساخرة بشأن إهدار ركلة ترجيح أخرجت الفريق من كأس الرابطة.',
 ['أعرب الفرنسي ويسلي فوفانا، مدافع تشيلسي، عن اعتذاره لجماهير «البلوز» بعد قرابة شهر على إغضابهم، بحسب CNN بالعربية.',
  'وكان فوفانا تلقى انتقادات واسعة بعد ظهوره في مقابلة على يوتيوب دون إذن الإدارة في نوفمبر/تشرين الثاني، تحدث فيها بشكل بدا ساخرًا عن إهداره ركلة ترجيح تسببت في إقصاء تشيلسي أمام ليفربول من الدور الرابع بكأس الرابطة.',
  '## «كنت أفكر في الاعتزال»',
  'وأثار تلميحه إلى أن وكلاءه حثوه على الاستمرار بسبب عقده الممتد حتى 2030 غضب الجماهير، إذ كان قد فكّر في الاعتزال بسبب إصابات مزمنة.',
  'وقال المدافع الفرنسي في تصريحات نقلتها شبكة «تي إن تي سبورتس» إنه يأسف لما حدث ويقدّر دعم الجماهير.'],
 'assets/img/stadium2.jpg','CNN بالعربية',
 'https://arabic.cnn.com/sport/article/2026/12/29/wesley-fofana-chelsea-fans',
 tags=['تشيلسي','فوفانا','رياضة']))
new.append(art('trend-arab-drama-2026-roundup-dec29','trend',
 'حصاد الدراما العربية 2026.. مسلسلات ونجوم صنعوا المشهد',
 'مسلسلات مصرية وسورية وخليجية حظيت بإشادة النقاد وحضور لافت في قوائم الأكثر مشاهدة على المنصات، داخل موسم رمضان وخارجه.',
 ['برزت خلال عام 2026 مجموعة من المسلسلات المصرية والسورية والخليجية التي حظيت بإشادة النقاد وسجلت حضورًا لافتًا في قوائم الأكثر مشاهدة على المنصات الرقمية، بحسب CNN بالعربية.',
  'وشمل الحصاد أعمالًا عُرضت في موسم دراما رمضان الماضي وأخرى خارج الموسم، مع تحول واضح في الإنتاج نحو المنصات واعتماد أكبر على النجوم الشباب.',
  '## نجوم الموسم',
  'وسلّط التقرير الضوء على أسماء أدوارها أحدثت جدلًا واسعًا على السوشيال ميديا، وأعمال ناقشت قضايا اجتماعية حساسة بلغة مختلفة عن الدراما التقليدية.'],
 'assets/img/azhar.jpg','CNN بالعربية',
 'https://arabic.cnn.com/entertainment/article/2026/12/29/arab-drama-roundup-2026-notable-series',
 tags=['دراما','فن','ترند']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-unsc-emergency-cuba-meeting-dec29':
        a['date']=DATE
        a['body']=a['body']+['## نتيجة الجلسة',
          'وافتتح الأمين العام للأمم المتحدة أنطونيو غوتيريش الجلسة بإدانة الضربة ووصفها بأنها «انتهاك للقانون الدولي»، وقال إنه «يجب أن تسود قوة القانون لا قانون القوة»، فيما دافعت واشنطن عن العملية عبر سفيرها مايك والتز.',
          'وأصدرت البرازيل وكندا والمكسيك إدانة مشتركة للهجوم وقعها وزراء خارجية الدول الثلاث.']
    if a['id']=='world-russia-strikes-ukraine-finland-missile-dec28':
        a['date']=DATE
        a['body']=a['body']+['## فنلندا تعزز دفاعاتها',
          'وأعلنت فنلندا خططًا لتحديث دفاعاتها الجوية وشراء رادار متقدم لكشف المسيّرات بقيمة 85 مليون دولار، بعد إسقاط صاروخ كروز روسي فوق أراضيها الأسبوع الماضي، بحسب الجزيرة.']
    if a['id']=='world-gaza-storm-floods-tents-toll-75k-dec29':
        a['date']=DATE
        a['body']=a['body']+['## ضحية جديدة',
          'وفي تطور منفصل، قتلت طفلة فلسطينية عمرها 10 سنوات بنيران إسرائيلية في قطاع غزة، بحسب الجزيرة، في وقت تتواصل فيه الخروقات رغم اتفاق وقف إطلاق النار.']
for a in d['articles']:
    if a['id']!='world-unsc-cuba-session-guterres-dec29': a['featured']=False

d['breaking_ticker']=['غوتيريش: ضربة كوبا «انتهاك للقانون الدولي»','مجلس الأمن يتبادل الاتهامات وواشنطن تدافع','ترامب: نقترب من «حسم» الموقف مع إيران','69 قتيلًا في سجن للدعم السريع خلال أسبوع']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks29n.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'29 ديسمبر 2026 | آخر مراجعة 9:00 م',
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
   'updated_date':'29/12/2026','updated_time':'21:31',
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
