# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-27T21:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('egypt-committee-living-standards-dec27','egypt',
 'مصر تشكّل لجنة مشتركة مع الأحزاب لتحسين مستوى المعيشة',
 'الحكومة قالت إن اللجنة ستبحث إجراءات تحسين الأوضاع المعيشية وتطوير جودة الخدمات وإتاحتها، على أن تنتهي من أعمالها خلال 30 يومًا.',
 ['شكّلت الحكومة المصرية لجنة مشتركة مع الأحزاب السياسية الممثلة في البرلمان، لبحث إجراءات تستهدف تحسين الأوضاع المعيشية للمواطنين وتطوير جودة الخدمات وإتاحتها، بحسب CNN بالعربية.',
  'وقالت الحكومة إن اللجنة ستنتهي من أعمالها خلال 30 يومًا، في وقت تواجه فيه البلاد ضغوطًا اقتصادية متزايدة.',
  '## ضغوط اقتصادية',
  'وتأتي الخطوة بعد أسابيع من الجدل حول الأسعار والخدمات، ومع تصاعد المطالب البرلمانية والحزبية بإجراءات تخفف الأعباء عن المواطنين.',
  'ولم تعلن الحكومة تفاصيل عن أعضاء اللجنة أو القطاعات التي ستبدأ بها، كما لم تحدد آليات تنفيذ ما سيسفر عنه عملها.'],
 'assets/img/parliament.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2026/12/27/egypt-forms-committee-to-improve-living-standards-economic-pressures',
 tags=['مصر','معيشة','حكومة']))
new.append(art('world-iran-nuclear-greater-determination-dec27','world',
 'إيران: سنواصل عملنا النووي «بعزم أكبر من ذي قبل»',
 'رئيس منظمة الطاقة الذرية الإيرانية قال إنه لم يطرأ أي انخفاض على وتيرة الأنشطة النووية أو نطاقها، واتهم الوكالة الدولية بالعمل على تقييم آثار الضربات لصالح أطراف أخرى.',
 ['قال رئيس منظمة الطاقة الذرية الإيرانية محمد إسلامي، الأحد، إن طهران ستواصل عملها النووي «بقوة أكبر من ذي قبل»، مضيفًا أنه لم يطرأ أي انخفاض على وتيرة الأنشطة النووية الإيرانية أو على نطاقها، بحسب بي بي سي عربي.',
  'وأكد إسلامي أن إجراء عمليات تفتيش للمنشآت النووية التي تعرضت للقصف يتطلب بروتوكولًا مكتوبًا متفقًا عليه من الطرفين، متهمًا الوكالة الدولية للطاقة الذرية بالسعي لتقييم آثار الضربات العسكرية لصالح أطراف أخرى.',
  '## ملف متصاعد',
  'وتأتي التصريحات في وقت تتزايد فيه الضغوط الدولية على طهران بشأن برنامجها النووي، مع استمرار التوتر الأمني في المنطقة بعد أشهر من المواجهة العسكرية.',
  'ولم تصدر حتى الآن ردود رسمية من الوكالة الدولية للطاقة الذرية على اتهامات إسلامي.'],
 'assets/img/tehran-skyline.jpg','BBC عربي',
 'https://www.bbc.com/arabic/articles/cqvggm99en79o',
 tags=['إيران','نووي','طهران']))
new.append(art('world-nepal-helicopter-crash-dec27','world',
 'نيبال: تحطم مروحية ومقتل كل من كانوا على متنها',
 'المروحية سقطت في قرية بيغو بمنطقة دولاكها شرقي نيبال على بعد نحو 160 كيلومترًا من كاتماندو، وكانت في طريقها إلى محطة لتوليد الكهرباء بالمياه.',
 ['قتل أربعة أشخاص في تحطم مروحية شرقي نيبال، الأحد، بحسب ما أعلنته الشرطة، وفق الجزيرة.',
  'وسقطت المروحية في قرية بيغو بمنطقة دولاكها، على بعد نحو 160 كيلومترًا (100 ميل) شرقي العاصمة كاتماندو، وكانت قد أقلعت من العاصمة متجهة إلى محطة لتوليد الكهرباء بالمياه.',
  '## حوادث متكررة',
  'وتشهد نيبال حوادث طيران متكررة بسبب التضاريس الجبلية الوعرة وتغيرات الطقس المفاجئة وضعف البنية التحتية للملاحة الجوية في المناطق النائية.',
  'ولم تعلن السلطات حتى الآن سبب الحادث، فيما فتحت تحقيقًا لمعرفة ملابساته.'],
 'assets/img/new-heli.jpg','Al Jazeera English',
 'https://www.aljazeera.com/news/2026/12/27/helicopter-crash-in-nepal-kills-all-four-on-board?traffic_source=rss',
 tags=['نيبال','طيران','حوادث']))
new.append(art('world-us-air-force-iran-war-report-dec27','world',
 'تقرير سري: سلاح الجو الأمريكي لم يكن مستعدًا لحرب مع إيران',
 'تقرير أعدته مؤسسة بحثية بتكليف من القوات الجوية الأمريكية رصد إخفاقات خطيرة في التخطيط والاستعداد والاتصالات وإدارة العمليات خلال الحرب على إيران.',
 ['كشف تقرير سري أعدته مؤسسة بحثية بتكليف من القوات الجوية الأمريكية عن إخفاقات خطيرة في التخطيط والاستعداد والاتصالات وإدارة العمليات خلال الحرب على إيران، بحسب الجزيرة.',
  'وحذر التقرير من أن استمرار هذه الثغرات قد يجعل الولايات المتحدة عاجزة عن خوض حروب مستقبلية بكفاءة، في وقت تتزايد فيه التحديات العسكرية في أكثر من جبهة.',
  '## ثغرات في الاتصالات',
  'وأشار التقرير إلى ضعف في تنسيق الاتصالات بين الوحدات وإدارة العمليات المشتركة، وهي عناصر حاسمة في أي مواجهة واسعة النطاق.',
  'ولم يصدر تعليق رسمي من البنتاغون على ما ورد في التقرير حتى الآن.'],
 'assets/img/pentagon.jpg','الجزيرة نت',
 'https://www.aljazeera.net/politics/2026/12/27/%d8%aa%d9%82%d8%b1%d9%8a%d8%b1-%d8%b3%d8%b1%d9%8a-%d9%8a%d9%83%d8%b4%d9%81-%d8%a3%d9%86-%d8%a7%d9%84%d9%82%d9%88%d8%a7%d8%aa-%d8%a7%d9%84%d8%ac%d9%88%d9%8a%d8%a9?traffic_source=rss',
 tags=['أمريكا','إيران','عسكري']))
new.append(art('economy-bhv-paris-closes-dec27','economy',
 'متجر «بي إتش في» العريق في باريس يغلق أبوابه بعد 170 عامًا',
 'المتجر الذي افتُتح عام 1856 أغلق نهائيًا مساء الأحد بعد إخفاق محاولات العثور على مشتر يضمن استمراره، وسط إقبال كبير على زيارته في يومه الأخير.',
 ['أغلق متجر «بي إتش في» (BHV Marais) العريق في باريس أبوابه نهائيًا مساء الأحد، بعد 170 عامًا على تأسيسه، إثر إخفاق محاولات العثور على مشتر يضمن استمراره، بحسب الجزيرة.',
  'وافتُتح المتجر عام 1856 على بعد خطوات من مبنى بلدية العاصمة الفرنسية، وبات من أبرز المتاجر التي أكسبت باريس شهرتها كوجهة للتسوق.',
  '## يوم أخير مزدحم',
  'وشهد المتجر إقبالًا كبيرًا من الزوار في يوم عمله الأخير، في مشهد يعكس ارتباط الباريسيين بمكان ظل جزءًا من ذاكرة المدينة التجارية لعقود.',
  'ويأتي الإغلاق في ظل أزمة أوسع تواجه متاجر التجزئة الكبرى في أوروبا، مع تراجع الإقبال على المتاجر التقليدية وصعود التجارة الإلكترونية.'],
 'assets/img/madrid-gran-via.jpg','الجزيرة نت',
 'https://www.aljazeera.net/ebusiness/2026/12/27/%d9%85%d8%aa%d8%ac%d8%b1-%d8%a8%d9%8a-%d8%a5%d8%aa%d8%b4-%d9%81%d9%8a-%d8%a8%d8%a7%d8%b1%d9%8a%d8%b3-%d9%8a%d8%ba%d9%84%d9%82?traffic_source=rss',
 tags=['فرنسا','تجارة','باريس']))
new.append(art('sports-ahly-zamalek-century-club-ruling-dec27','sports',
 'المحكمة الإدارية العليا تحسم الجدل حول لقب «نادي القرن» بين الأهلي والزمالك',
 'الأهلي أعلن قرار المحكمة الإدارية العليا في الطعن الذي تقدم به الزمالك بشأن أحقية لقب «نادي القرن»، في ملف ظل محل جدل لسنوات.',
 ['أعلن الأهلي المصري عبر حساباته في منصات التواصل الاجتماعي، الأحد، قرار المحكمة الإدارية العليا بشأن طعن الزمالك فيما يخص أحقية لقب «نادي القرن»، بحسب CNN بالعربية.',
  'وقال النادي إن المحكمة قضت في الطعن، دون أن يصدر حتى الآن بيان رسمي من الزمالك أو من الاتحاد المصري لكرة القدم بشأن القرار.',
  '## جدل قديم',
  'ويعود اللقب إلى تصنيف تاريخي للأندية صدر قبل سنوات، ويعتبره كل من الأهلي والزمالك وجماهيرهما محل مطالبة، ما جعله ملفًا متجددًا في الساحة الرياضية المصرية.',
  'ويأتي الحكم في وقت يشهد فيه الكرة المصرية جدلًا واسعًا حول بطولة كأس السوبر، بعد اعتذار الأهلي عن المشاركة فيها.'],
 'assets/img/stadium.jpg','CNN بالعربية',
 'https://arabic.cnn.com/sport/article/2026/12/27/al-ahly-zamalek-club-of-the-century',
 tags=['مصر','الأهلي','الزمالك']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-sudan-clashes-qalabat-border-dec25':
        a['date']=DATE
        a['title']='السودان يعلن إثيوبيا «دولة معتدية» ودول عربية وإسلامية تحذر من تداعيات العبور'
        a['body']=a['body']+['## «دولة معتدية»',
          'وأعلن مجلس الأمن والدفاع في السودان، الأحد، أن إثيوبيا «دولة معتدية»، بعد هجمات لقوات الدعم السريع على مناطق شرقي البلاد قالت الخرطوم إنها انطلقت من الأراضي الإثيوبية، بحسب CNN بالعربية.',
          'وقال المجلس، المنعقد برئاسة الفريق عبد الفتاح البرهان، إن الخرطوم «تمتلك الأدلة الكافية» على تورط أديس أبابا، في أعلى تصنيف رسمي سوداني للتصعيد.',
          'في المقابل، شددت إثيوبيا على أن «قوات الدعم السريع لم تشن هجومًا من الأراضي الإثيوبية»، متمسكة بنفيها القاطع، بحسب الجزيرة.',
          '## تحذيرات عربية وإسلامية',
          'وحذرت دول عربية وإسلامية، الأحد، من تداعيات عبور قوات الدعم السريع من إثيوبيا إلى السودان، داعية إلى ضبط النفس وعدم توسيع رقعة القتال، في وقت تتزايد فيه المخاوف من انزلاق المنطقة إلى مواجهة أوسع.']
        a['featured']=True; a['breaking']=True
    if a['id']=='world-cameroon-tiakola-stampede-dec27':
        a['date']=DATE
        a['title']='الكاميرون.. 21 قتيلًا و31 مصابًا في تدافع قبل حفل تياكولا'
        a['summary']='التدافع وقع مساء السبت عند مدخل ستاد ناغوا-إيكيل العسكري في ياوندي قبل حفل الرابر الفرنسي، والحكومة عقدت اجتماعًا لإدارة الأزمة.'
        a['body']=a['body']+['## حصيلة رسمية',
          'ولقي ما لا يقل عن 21 شخصًا مصرعهم وأصيب 31 آخرون في تدافع حشود لحضور حفل موسيقي داخل استاد رياضي في العاصمة الكاميرونية ياوندي، بحسب بي بي سي عربي.',
          'ووقعت الحادثة عند مدخل ستاد ناغوا-إيكيل العسكري مساء السبت، حيث كان مقررًا أن يحيي الرابر الفرنسي تياكولا حفلًا ضمن جولة فنية في المنطقة.',
          'وعقد صباح الأحد اجتماع حكومي لإدارة الأزمة برئاسة وزير الإدارة الإقليمية بول أتانغا، الذي تحدث للصحفيين عن الحادث وأعلن إجراءات التعامل معه.']
    if a['id']=='world-ukraine-long-range-strike-dec27':
        a['date']=DATE
        a['body']=a['body']+['## ضحايا في دونيتسك',
          'وفي تطور لاحق، أعلن مسؤولون محليون مقتل 13 شخصًا على الأقل في موجة ضربات روسية استهدفت مناطق في أوكرانيا، بينهم أربعة في مقاطعة دونيتسك، بحسب الجزيرة.',
          'وقال حاكم دونيتسك فاديم فيلاشكين إن الضربات دمرت جزئيًا بنايتين سكنيتين مرتفعتين وألحقت أضرارًا بعشر بنايات أخرى.']
    if a['id']=='world-bangladesh-alert-hasina-return-dec25':
        a['date']=DATE
        a['body']=a['body']+['## احتجاجات متصارعة',
          'وشهدت بنغلاديش، الأحد، احتجاجات متصارعة حول خطط عودة رئيسة الوزراء المخلوعة الشيخة حسينة، مع تصاعد التوتر في الشارع السياسي قبل موعد العودة المحتمل، بحسب الجزيرة.']
    if a['id']=='sports-man-united-nottingham-boxing-day-dec26':
        a['date']=DATE
        a['title']='مانشستر يونايتد يفوز على نوتنغهام 2-0 ويخرج من منطقة الهبوط'
        a['body']=a['body']+['## النتيجة',
          'وفاز مانشستر يونايتد على نوتنغهام فورست 2-0 في «البوكسينغ داي»، بهدفين ليوري تيليمانس وماركوس راشفورد، ليخرج من المراكز الثلاثة الأخيرة في الدوري الإنجليزي الممتاز، بحسب الجزيرة.',
          'وكان يونايتد قد أنهى يوم عيد الميلاد في قاع الجدول للمرة الأولى منذ عام 1936، ما زاد الضغط على الفريق قبل المباراة.']

for a in d['articles']:
    if a['id']!='world-sudan-clashes-qalabat-border-dec25': a['featured']=False

d['breaking_ticker']=['السودان يعلن إثيوبيا «دولة معتدية»','21 قتيلًا في تدافع قبل حفل تياكولا بالكاميرون','13 قتيلًا في ضربات روسية بأوكرانيا','مانشستر يونايتد يخرج من منطقة الهبوط']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks27n.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'27 ديسمبر 2026 | آخر مراجعة 9:00 م',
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
   'note':'أسعار الدولار من البنوك كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك (عدد أقل من البنوك في عطلة الأحد).',
   'updated_date':'27/12/2026','updated_time':'19:01',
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
