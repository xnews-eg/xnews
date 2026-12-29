# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-29T13:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-britain-cannot-support-cuba-strike-dec29','world',
 'بريطانيا: لا نستطيع دعم الضربة الأمريكية على كوبا.. لم نرَ دليلًا يبررها',
 'وزير الخارجية إد ميليباند قال إن حكومته لا تستطيع تأييد الهجوم لأنها لم ترَ الأدلة التي تبرره، في أول موقف بريطاني صريح بعد الضربات.',
 ['قال وزير الخارجية البريطاني إد ميليباند إن حكومته لا تستطيع دعم الهجوم الأمريكي على كوبا، لأنها لم ترَ أدلة تبرر العمل العسكري، بحسب الجزيرة.',
  'ويأتي الموقف البريطاني بعد يوم من تأكيد ترامب أن الضربات استهدفت مواقع لتخزين الأسلحة و«استُكملت بنجاح»، ووسط انقسام بين الحلفاء الغربيين حول شرعية العملية.',
  '## «قد نكمل العملية»',
  'وكان ترامب لمّح في وقت سابق الثلاثاء إلى إمكانية تنفيذ تحرك عسكري إضافي ضد كوبا، قائلًا «قد نُكمل العملية»، بحسب CNN بالعربية، فيما أعلنت كوبا قطع علاقاتها الدبلوماسية مع واشنطن.',
  'ويتزامن ذلك مع اجتماع طارئ لمجلس الأمن الدولي يعقد اليوم عند الساعة 15:00 بتوقيت غرينتش لبحث الضربات، بطلب روسي صيني.'],
 'assets/img/pentagon.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/29/britain-cannot-support-us-strike-on-cuba-foreign-secretary-says',
 featured=True,breaking=True,tags=['كوبا','بريطانيا','أمريكا']))
new.append(art('world-gaza-storm-floods-tents-toll-75k-dec29','world',
 'خيام النازحين تغرق في غزة.. والحصيلة ترتفع إلى 75 ألف قتيل',
 'لجنة الطوارئ الشتوية حذّرت من أن 230 ألف أسرة معرضة لخطر الغرق مع موجة أمطار جديدة، فيما أعلنت وزارة الصحة ارتفاع حصيلة القتلى إلى 75 ألفًا.',
 ['غمرت مياه الأمطار خيام النازحين في مخيم النصيرات وسط قطاع غزة، مع موجة طقس سيئ جديدة، بحسب الجزيرة.',
  'وحذّرت لجنة الطوارئ الشتوية في غزة من أن 230 ألف أسرة معرضة لخطر الغرق مع استمرار الأمطار، وقال مسؤولون إن المنخفض الجديد يشكل «خطرًا شديدًا» على الخيام المتضررة أصلًا.',
  '## حصيلة جديدة',
  'وفي الوقت نفسه، أعلنت وزارة الصحة في القطاع ارتفاع حصيلة القتلى الفلسطينيين إلى 75 ألفًا منذ بدء الحرب في أكتوبر/تشرين الأول 2023، بعد مقتل الممرض أنور أبو ريالة، بحسب CNN بالعربية.',
  'وقالت الوزارة إن أكثر من 1800 شخص قُتلوا وأُصيب أكثر من 6600 منذ دخول اتفاق وقف إطلاق النار حيز التنفيذ في أكتوبر/تشرين الأول 2025، فيما تعهدت الحكومة الإسرائيلية الجديدة برئاسة غادي آيزنكوت بالالتزام بالاتفاق.'],
 'assets/img/gaza-deir.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/29/gaza-tents-flooded-as-officials-warn-storm-poses-extreme-danger',
 tags=['غزة','طقس','حصيلة']))
new.append(art('world-india-manipur-seven-killed-dec29','world',
 'مقتل 7 في تجدد العنف العرقي بولاية مانيبور الهندية',
 'حزب سابق في الولاية طالب بالتحقيق في كمين دامٍ، وسط استمرار الاشتباكات بين الجماعات العرقية منذ 2023.',
 ['قتل سبعة أشخاص على الأقل في تجدد أعمال العنف العرقي في ولاية مانيبور شمال شرق الهند، بحسب الجزيرة.',
  'وطالب رئيس الوزراء السابق للولاية باتخاذ إجراءات عاجلة بعد كمين دامٍ، وسط استمرار المواجهات بين الجماعات العرقية في الولاية منذ مايو/أيار 2023.',
  '## نزاع مستمر',
  'وأدى النزاع خلال السنوات الماضية إلى مقتل مئات الأشخاص ونزوح عشرات الآلاف، مع تعثر محاولات المصالحة بين المجموعتين الرئيسيتين في الولاية.'],
 'assets/img/stock.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/29/seven-killed-as-ethnic-violence-flares-in-indias-manipur',
 tags=['الهند','مانيبور','عنف']))
new.append(art('world-south-sudan-kiir-election-campaign-dec29','world',
 'سلفا كير يطلق حملته لولاية جديدة في أول انتخابات بجنوب السودان',
 'رئيس جنوب السودان يسعى لتمديد حكمه الذي تجاوز 15 عامًا، في أول انتخابات وطنية منذ الاستقلال في 2011.',
 ['أطلق رئيس جنوب السودان سلفا كير حملته الانتخابية لولاية جديدة، بعد أكثر من 15 عامًا في السلطة، بحسب الجزيرة.',
  'وتستعد البلاد لأول انتخابات وطنية منذ استقلالها في 2011، بعد سلسلة تأجيلات متكررة للاستحقاق الانتخابي.',
  '## تحديات',
  'ويواجه البلد أزمة اقتصادية حادة واشتباكات متفرقة في بعض الولايات، إلى جانب خلافات حول ترتيبات الانتخابات مع المعارضة المسلحة.'],
 'assets/img/stock.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/29/salva-kiir-seeks-to-extend-15-year-rule-in-south-sudan-election',
 tags=['جنوب السودان','انتخابات','أفريقيا']))
new.append(art('sports-football-video-support-fvs-explainer-dec29','sports',
 'نظام دعم الفيديو FVS.. تقنية تمنح المدرب حق الاعتراض على الحكم',
 'النظام الجديد يسمح لكل مدرب بعدد محدد من الاعتراضات في المباراة، على غرار التنس، وسط جدل حول تأثيره على سلطة الحكام.',
 ['يتيح نظام دعم الفيديو في كرة القدم (FVS) لمدربي الفرق حق الاعتراض على قرارات الحكام بعدد محدد من المرات في المباراة، بحسب بي بي سي عربي.',
  'ويشبه النظام ما هو معمول به في التنس، حيث يرفع المدرب بطاقة أو إشارة للاعتراض، فيراجع الحكم أو غرفة الفيديو الحالة ويصدر قرارًا.',
  '## أين يُطبق؟',
  'ويُختبر النظام في مسابقات محدودة ضمن تجارب الاتحاد الدولي لكرة القدم (فيفا)، مع جدل بين من يراه يقلل الأخطاء ومن يرى أنه يضعف سلطة الحكم داخل الملعب.',
  'ولم يتضح بعد موعد التطبيق الشامل، في وقت تتزايد فيه أدوات التقنية في اللعبة من تقنية خط المرمى إلى المساعد المرئي.'],
 'assets/img/stadium.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/c6wyyjg4vy71o',
 tags=['كرة القدم','فيفا','تقنية']))
new.append(art('odd-white-sands-gypsum-sledding-dec29','odd',
 'منحدرات تشبه الثلوج في نيو مكسيكو.. تزلج طوال العام على الرمال الجبسية',
 'حديقة «وايت ساندز» الوطنية الأمريكية تبدو مغطاة بالثلوج، لكنها في الحقيقة كثبان من الجبس تتيح التزلج بالمزلجة على مدار السنة.',
 ['قد يظن الزائر أن الكثبان الشاهقة في حديقة «وايت ساندز» الوطنية بولاية نيو مكسيكو الأمريكية مغطاة بالثلوج، لكنها في الحقيقة مكوّنة من الجبس، بحسب CNN بالعربية.',
  'وتتيح هذه الكثبان للزوار ممارسة التزلج بالمزلجة على مدار العام، في تجربة نادرة لا تحتاج إلى ثلج ولا إلى موسم بارد.',
  '## تحذيرات',
  'لكن الحديقة تحذّر من أن الرمال الجبسية الناعمة قد تخفي مخاطر على الزوار، وتنصح بإرشادات خاصة للمشي والتزلج على الكثبان.'],
 'assets/img/new-zoo.jpg','CNN بالعربية',
 'https://arabic.cnn.com/travel/video/2026/12/29/v207838-ancientsecrets-whitesands-sledding',
 tags=['أمريكا','طبيعة','طرايف']))
new.append(art('trend-2026-archaeology-discoveries-mena-dec29','trend',
 'حصاد 2026.. أبرز الاكتشافات الأثرية في مصر والعالم العربي',
 'من مصر إلى السعودية والإمارات، شهد العام سلسلة اكتشافات ألقت ضوءًا على المعتقدات الجنائزية وحياة المجتمعات القديمة.',
 ['شهد عام 2026 سلسلة من الاكتشافات الأثرية اللافتة في الشرق الأوسط وشمال أفريقيا، وبرزت مصر بوفرة اكتشافاتها وتنوّعها، بحسب CNN بالعربية.',
  'وكشفت بعض الاكتشافات جوانب جديدة من المعتقدات والطقوس الجنائزية لدى الحضارات القديمة، بينما أتاح بعضها فهمًا أعمق لطبيعة الحياة في المنطقة قبل آلاف السنين.',
  '## من مصر إلى الإمارات',
  'وفي الإمارات، كشفت دراسة لرفات بشرية عُثر عليها في موقع «البحيص 18» بإمارة الشارقة عن جوانب إنسانية وطبية لافتة من حياة المجتمعات القديمة، إلى جانب اكتشافات أخرى في السعودية ومصر.'],
 'assets/img/azhar.jpg','CNN بالعربية',
 'https://arabic.cnn.com/travel/article/2026/12/29/significant-archeological-discoveries-mena-region-2026',
 tags=['آثار','مصر','ترند']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-unsc-emergency-cuba-meeting-dec29':
        a['date']=DATE
        a['body']=a['body']+['## موقف بريطاني وتهديد بجولة جديدة',
          'وفي تطور لاحق الثلاثاء، قال وزير الخارجية البريطاني إد ميليباند إن حكومته لا تستطيع دعم الهجوم الأمريكي لأنها لم ترَ أدلة تبرره، بحسب الجزيرة.',
          'ولمّح ترامب إلى إمكانية تنفيذ تحرك عسكري إضافي ضد كوبا قائلًا «قد نُكمل العملية»، فيما يتجه مجلس الأمن إلى اجتماع عند الساعة 15:00 بتوقيت غرينتش.']
    if a['id']=='world-sudan-gadarif-displacement-ethiopia-dec29':
        a['date']=DATE
        a['body']=a['body']+['## قلق أممي',
          'وأعرب مسؤول الشؤون الإنسانية في الأمم المتحدة توم فليتشر عن قلقه إزاء تصاعد القتال قرب الحدود مع إثيوبيا، وقال إن المنظمة تلقت تقارير «مقلقة» عن سقوط ضحايا مدنيين وفرار آلاف الأشخاص، بحسب بي بي سي عربي.']
for a in d['articles']:
    if a['id']!='world-britain-cannot-support-cuba-strike-dec29': a['featured']=False

d['breaking_ticker']=['بريطانيا: لا نستطيع دعم الضربة الأمريكية على كوبا','خيام النازحين تغرق في غزة والحصيلة 75 ألفًا','مقتل 7 في تجدد العنف بمانيبور الهندية','مجلس الأمن يبحث كوبا 5 م بتوقيت القاهرة']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks29p.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'29 ديسمبر 2026 | آخر مراجعة 1:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'28 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.8320,'sell':53.9320},
   {'code':'EUR','name':'اليورو','buy':57.4334,'sell':57.7666},
   {'code':'SAR','name':'الريال السعودي','buy':14.3437,'sell':14.3742},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.6557,'sell':14.6858},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':68.6466,'sell':69.0114}],
 'gold_rates':[{'label':'عيار 24','price':6411},{'label':'عيار 21','price':5610},{'label':'عيار 18','price':4809},{'label':'الجنيه الذهب','price':44880}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك.',
   'updated_date':'29/12/2026','updated_time':'13:12',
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
