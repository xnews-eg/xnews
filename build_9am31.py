# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-31T09:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-riyadh-ballistic-missile-intercepted-dec31','world',
 'التحالف يدمر صاروخًا باليستيًا باتجاه الرياض.. ودوي انفجار في العاصمة السعودية',
 'التحالف بقيادة السعودية أعلن اعتراض صاروخ أطلقته «أنصار الله» باتجاه منطقة الرياض، بعد تحذير من تهديد جوي ورسائل للسكان قرب برج مجدول.',
 ['قال التحالف الذي تقوده السعودية، الخميس، إنه دمّر صاروخًا باليستيًا أطلقته جماعة أنصار الله الحوثية باتجاه منطقة الرياض، بعد أن هدد الحوثيون في وقت سابق برجًا تجاريًا في العاصمة السعودية، بحسب بي بي سي عربي.',
  'وسُمع دوي انفجار في العاصمة السعودية في وقت مبكر يوم الخميس، وفق مراسل وكالة فرانس برس، بعد أن أصدرت السلطات لفترة وجيزة تحذيرًا من تهديد جوي.',
  '## رسائل تحذيرية',
  'وتلقى قاطنون بجوار برج مجدول في الرياض رسالة تحذيرية تفيد بأن «المنطقة تتعرض لتهديد جوي معاد. يرجى التزام الهدوء واتباع التعليمات الرسمية والتوجه إلى أقرب مكان آمن داخل مبنى أو غرفة داخلية بعيدًا عن النوافذ».',
  'ويأتي ذلك بعد سلسلة هجمات حوثية على منشآت سعودية، بينها استهداف ناقلة في مصفاة جازان وسقوط مقذوف في المنطقة، في تصعيد غير مسبوق داخل العمق السعودي.'],
 'assets/img/riyadh-skyline.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/c8zxx1yq2lv9o',
 featured=True,breaking=True,tags=['السعودية','الحوثيون','الرياض']))
new.append(art('world-new-year-ceasefire-russia-ukraine-dec31','world',
 'وقف إطلاق النار برأس السنة يدخل حيّز التنفيذ بين روسيا وأوكرانيا بعد ضربات دامية',
 'الهدنة بدأت بعد ساعات من تبادل ضربات أوكرانية وروسية، في وقت تتحدث فيه واشنطن عن مساعٍ لتمديدها.',
 ['دخل وقف إطلاق النار المرتبط برأس السنة حيّز التنفيذ بين روسيا وأوكرانيا، بعد ساعات من ضربات دامية متبادلة، بحسب CNN بالعربية.',
  'وتبادل الطرفان الضربات قبل بدء الهدنة، فيما تحدثت تقارير عن سقوط ضحايا وإصابة منشآت مدنية، بينها روضة أطفال في كييف.',
  '## أسرى وهدنة',
  'وتزامن ذلك مع إعلان الإمارات نجاح وساطة مع الولايات المتحدة لتبادل 700 أسير بين البلدين، في وقت يترقب فيه الأوكرانيون ما إذا كانت الهدنة ستصمد بعد الأول من يناير.'],
 'assets/img/new-heli.jpg','CNN بالعربية',
 'https://arabic.cnn.com/world/article/2026/12/31/new-year-ceasefire-takes-effect-hours-after-deadly-russia-ukraine-strikes',
 tags=['أوكرانيا','روسيا','هدنة']))
new.append(art('world-trump-weighs-new-iran-strikes-dec31','world',
 'مصادر: ترامب يدرس بجدية شن ضربات جديدة على إيران ولم يعطِ الضوء الأخضر بعد',
 'اجتماع «رفيع المستوى» في إدارة ترامب بحث الخطوات المقبلة تجاه إيران، في وقت يقول فيه الرئيس إن واشنطن «على أعتاب حسم الموقف».',
 ['قال مسؤولان في الإدارة الأمريكية لشبكة CNN إن اجتماعًا رفيع المستوى برئاسة الرئيس دونالد ترامب بحث الخطوات المقبلة تجاه إيران، وإن ترامب يدرس بجدية شن ضربات جديدة لكنه لم يعطِ الضوء الأخضر بعد.',
  'ويأتي ذلك بعد تصريحات ترامب بأن الولايات المتحدة «على أعتاب حسم الموقف مع إيران»، وبعد جلسة مجلس الأمن حول كوبا.',
  '## حساسية التوقيت',
  'وتثير الفكرة قلقًا في المنطقة، خاصة مع استمرار التوتر في مضيق هرمز وحوادث استهداف ناقلات الغاز القطرية، وسط تحذيرات من فتح جبهة جديدة.'],
 'assets/img/tehran-skyline.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2026/12/31/trump-and-cabinet-officials-meet-wednesday-to-discuss-next-steps-on-iran',
 tags=['إيران','أمريكا','ترامب']))
new.append(art('world-trump-order-somalia-remittances-dec31','world',
 'ترامب يوقع أمرًا يمنع تحويلات الأموال إلى الصومال من الولايات المتحدة أو عبرها',
 'البنك المركزي الصومالي حذر من أن القيود قد تدفع التحويلات إلى قنوات غير رسمية وتضر أسرًا هشة تعتمد على الأموال المرسلة.',
 ['وقّع الرئيس الأمريكي دونالد ترامب أمرًا يمنع تحويلات الأموال إلى الصومال من الولايات المتحدة أو عبرها، بحسب الجزيرة.',
  'وحذر البنك المركزي الصومالي من أن القيود قد تدفع المعاملات المالية إلى قنوات غير رسمية وتضر أسرًا هشة تعتمد على التحويلات.',
  '## شريان اقتصادي',
  'وتُعد التحويلات المالية من المغتربين شريانًا رئيسيًا للاقتصاد الصومالي، وتغطي جزءًا كبيرًا من نفقات الأسر والمساعدات الإنسانية في بلد يتعافى من عقود من الصراع والجفاف.'],
 'assets/img/stock.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/31/trump-signs-order-banning-money-transfers-to-somalia-from-or-through-us',
 tags=['الصومال','أمريكا','اقتصاد']))
new.append(art('world-lula-dismisses-cuba-drone-claims-dec31','world',
 'لولا يرفض مزاعم أمريكا عن برنامج مسيّرات كوبا: تُستخدم لتبرير الهجوم',
 'الرئيس البرازيلي شكك في صحة الادعاءات وتساءل إن كانت تُستخدم لتبرير ضربات عسكرية على الجزيرة، في وقت يتسع فيه الرفض الدولي.',
 ['رفض الرئيس البرازيلي لويز إيناسيو لولا دا سيلفا المزاعم الأمريكية بأن برنامج مسيّرات كوبا يشكل تهديدًا للولايات المتحدة، وتساءل إن كانت الادعاءات تُستخدم لتبرير هجوم عسكري على الجزيرة، بحسب الجزيرة.',
  'ويأتي الموقف البرازيلي بعد إدانة مشتركة من البرازيل وكندا والمكسيك للضربات، وبعد تشكيك ألمانيا وفرنسا وبريطانيا في شرعيتها.',
  '## عزلة متزايدة',
  'وتجد إدارة ترامب نفسها أمام انتقادات واسعة من حكومات أمريكا اللاتينية وأوروبا، في وقت تتواصل فيه الضغوط على هافانا.'],
 'assets/img/new-havana.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/31/brazils-president-dismisses-us-claims-about-cubas-drone-programme',
 tags=['كوبا','البرازيل','أمريكا']))
new.append(art('world-guterres-farewell-unifil-mandate-ends-dec31','world',
 'غوتيريش يودع منصب أمين عام الأمم المتحدة ويشيد بمهمة «يونيفيل» مع انتهاء تفويضها',
 'الأمين العام قال إن قوات اليونيفيل ستنسحب من لبنان بحلول نهاية 2027، مشيدًا بدورها في الجنوب خلال سنوات عملها.',
 ['يودع أنطونيو غوتيريش منصب أمين العام للأمم المتحدة في نهاية عامه الأخير، وأشاد بمهمة قوات «يونيفيل» في لبنان مع انتهاء تفويضها، بحسب الجزيرة.',
  'وقال غوتيريش إن قوات اليونيفيل ستنسحب من لبنان بحلول نهاية 2027، مشيدًا بدورها في جنوب البلاد على مدى عقود.',
  '## مرحلة انتقالية',
  'ويثير انتهاء التفويض قلقًا في جنوب لبنان مع استمرار الخروقات الإسرائيلية والتصعيد الأخير، في وقت تبحث فيه بيروت عن ترتيبات أمنية بديلة.'],
 'assets/img/new-beqaa.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/31/guterres-praises-unifil-mission-in-lebanon-as-peacekeepers-mandate-ends',
 tags=['الأمم المتحدة','لبنان','يونيفيل']))
new.append(art('world-btselem-israel-killed-palestinian-every-six-hours-dec31','world',
 '«بتسلئيم»: إسرائيل قتلت فلسطينيًا كل ست ساعات في 2026',
 'منظمة حقوقية إسرائيلية وثّقت هدمًا قياسيًا في الضفة الغربية وتهجير 22 تجمعًا فلسطينيًا بالكامل خلال العام.',
 ['قالت منظمة «بتسلئيم» الحقوقية الإسرائيلية إن إسرائيل قتلت فلسطينيًا واحدًا كل ست ساعات خلال عام 2026، بحسب الجزيرة.',
  'ووثّقت المنظمة عمليات هدم قياسية في الضفة الغربية المحتلة، وتهجير 22 تجمعًا فلسطينيًا بالكامل، إلى جانب قيود متزايدة على التنقل والبناء.',
  '## أرقام العام',
  'وتأتي الأرقام في وقت تتواصل فيه العمليات العسكرية في غزة والضفة، مع تقارير دولية تحذر من تفاقم الأوضاع الإنسانية والقانونية.'],
 'assets/img/gaza-deir.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/31/israel-killed-one-palestinian-every-six-hours-in-2026-btselem-says',
 tags=['فلسطين','إسرائيل','حقوق']))
new.append(art('world-hawaii-wildfire-900-football-fields-dec31','world',
 'حريق يلتهم مساحة تعادل 900 ملعب كرة قدم في هاواي.. مروحيات عسكرية تتدخل',
 'حريق أعشاب وشجيرات قرب كايلوا كونا في الجزيرة الكبرى دفع الحرس الوطني إلى استخدام مروحيات لإسقاط المياه.',
 ['شاركت مروحيات تابعة للحرس الوطني في هاواي في مكافحة حريق بالأعشاب والشجيرات قرب منطقة كايلوا كونا في الجزيرة الكبرى، الثلاثاء، بحسب CNN بالعربية.',
  'والتهم الحريق مساحة تعادل نحو 900 ملعب كرة قدم، في وقت تواجه فيه الجزر ظروف جفاف ورياحًا تزيد سرعة انتشار النيران.',
  '## ذكريات 2023',
  'ويأتي الحريق في وقت لا تزال فيه هاواي تتعافى من حرائق 2023 التي دمرت بلدة لاهينا في ماوي وأسفرت عن مقتل أكثر من 100 شخص.'],
 'assets/img/rain.jpg','CNN بالعربية',
 'https://arabic.cnn.com/world/video/2026/12/31/v207931-hawaii-national-guard-waterbombs-wildfires-from-helicopters',
 tags=['هاواي','حرائق','كوارث']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='economy-jazan-refinery-vessel-hit-dec30':
        a['date']=DATE
        a['body']=a['body']+['## صاروخ باليستي نحو الرياض',
          'وفي تصعيد أكبر، أعلن التحالف الخميس تدمير صاروخ باليستي أطلقته «أنصار الله» باتجاه منطقة الرياض، بعد سماع دوي انفجار في العاصمة وتحذير من تهديد جوي، بحسب بي بي سي عربي.']
    if a['id']=='world-trump-cuba-good-talks-conditions-dec30':
        a['date']=DATE
        a['body']=a['body']+['## «لن نخضع»',
          'وتعهد الرئيس الكوبي بعدم «الخضوع لإمبراطورية» الولايات المتحدة، بحسب بي بي سي عربي، فيما رفض الرئيس البرازيلي لولا مزاعم واشنطن عن برنامج مسيّرات كوبا وتساءل إن كانت تُستخدم لتبرير الهجوم.']
for a in d['articles']:
    if a['id']!='world-riyadh-ballistic-missile-intercepted-dec31': a['featured']=False

d['breaking_ticker']=['التحالف يدمر صاروخًا باليستيًا باتجاه الرياض','دوي انفجار في العاصمة السعودية وتحذير من تهديد جوي','وقف إطلاق النار برأس السنة بين روسيا وأوكرانيا','مصادر: ترامب يدرس ضربات جديدة على إيران']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks31m.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'31 ديسمبر 2026 | آخر مراجعة 9:00 ص',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'30 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.4217,'sell':53.5217},
   {'code':'EUR','name':'اليورو','buy':56.6590,'sell':56.9096},
   {'code':'SAR','name':'الريال السعودي','buy':14.2325,'sell':14.2648},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.5432,'sell':14.5740},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':67.8669,'sell':68.1920}],
 'gold_rates':[{'label':'عيار 24','price':6343},{'label':'عيار 21','price':5550},{'label':'عيار 18','price':4757},{'label':'الجنيه الذهب','price':44400}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك. في فرق واضح بين بنوك مصرية عند 53.83/53.93 وبنوك خليجية عند 53.33–53.53.',
   'updated_date':'31/12/2026','updated_time':'08:22',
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
