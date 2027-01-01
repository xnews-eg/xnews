# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2027-01-01T21:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-british-embassy-withdraws-staff-tehran-jan1','world',
 'بريطانيا تسحب موظفيها من سفارتها في طهران مؤقتًا وتكشف السبب',
 'الخارجية البريطانية تشير إلى «الوضع الأمني» المستمر وتقول إن العمل يتواصل عن بُعد، في خطوة ثانية من نوعها بعد فبراير ويوليو 2026.',
 ['قالت وزارة الخارجية البريطانية، الجمعة، إن السفارة البريطانية في طهران سحبت موظفيها الدبلوماسيين مؤقتًا، مشيرة إلى «الوضع الأمني» المستمر، لكنها تواصل العمل عن بُعد، بحسب CNN بالعربية.',
  'ويأتي سحب الموظفين عقب خطوات مماثلة اتخذتها الحكومة البريطانية في فبراير ويوليو 2026.',
  '## خلفية التوتر',
  'وتأتي الخطوة بعد تقارير أفادت بأن الرئيس الأمريكي دونالد ترامب كان يفكر في شن ضربات جديدة على إيران، رغم أنه قال مساء الخميس إن ليست لديه خطط «وشيقة» لضربة، وإنه «لو كان ينوي القيام بأمر كهذا فلن يخبر» أحدًا.',
  'وتستضيف طهران الجمعة اجتماعًا لوزراء خارجية خمس دول بينها السعودية ومصر وقطر، في محاولة لبناء آلية أمن إقليمي.'],
 'assets/img/tehran-skyline.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2027/01/01/british-embassy-withdraws-staff-tehran-security-situation',
 featured=True,breaking=True,tags=['إيران','بريطانيا','طهران']))
new.append(art('world-projectile-near-tanker-gulf-oman-jan1','world',
 'هيئة بحرية بريطانية: سقوط مقذوف قرب ناقلة نفط في خليج عمان',
 'التحذير البحري الأول في 2027 يحمل الرقم 001-27، ويشير إلى حادث على بعد 10 أميال شمال صحار، مع سلامة الطاقم وعدم تضرر السفينة.',
 ['أعلنت هيئة عمليات التجارة البحرية البريطانية سقوط مقذوف مجهول بالقرب من ناقلة نفط في خليج عمان، وسط استمرار التوترات الأمنية التي تهدد حركة الملاحة في المنطقة، بحسب فيتو.',
  'وأوضحت الهيئة، في أول تحذير بحري تصدره خلال 2027 ويحمل الرقم «001-27»، أنها تلقت بلاغًا من طرف ثالث عن وقوع حادث على بعد 10 أميال بحرية شمال مدينة صحار بسلطنة عمان.',
  '## سلامة الطاقم',
  'وأضافت أن مقذوفًا مجهولًا سقط في مياه البحر على مسافة قريبة من الناقلة، مؤكدة سلامة جميع أفراد الطاقم وعدم تعرض السفينة لأي أضرار.',
  'ويأتي الحادث في وقت تتزايد فيه حوادث استهداف الناقلات في المنطقة، مع إعلان إيران احتراق 13 ناقلة نفط في مضيق هرمز خلال ليلتين.'],
 'assets/img/hormuz.jpg','فيتو',
 'https://www.vetogate.com/5803465',
 breaking=True,tags=['خليج عمان','ناقلات','ملاحة']))
new.append(art('world-yemen-army-houthis-shell-mosque-taiz-jan1','world',
 'الجيش اليمني يتهم الحوثيين بقصف المصلين في مسجد بتعز',
 'الحكومة اليمنية تتهم الجماعة بقصف مصلين في مسجد بتعز «على نهج داعش والقاعدة»، والجزيرة تقول إن الحكومة طالبت بتحرك أممي.',
 ['ندد الجيش اليمني التابع للحكومة المعترف بها دوليًا بقصف استهدف مصلين في مسجد بمدينة تعز، واتهم جماعة أنصار الله الحوثية بتنفيذه «على نهج داعش والقاعدة»، بحسب CNN بالعربية.',
  'وأفادت الجزيرة بأن الحكومة اليمنية اتهمت الحوثيين بقصف المسجد، ودعت الأمم المتحدة إلى التحرك، في وقت تتواصل فيه المعارك في المحافظة الواقعة جنوب غرب البلاد.',
  '## تصعيد متبادل',
  'ويأتي ذلك بعد يوم من غارة جوية استهدفت مساكن في مصنع للأسمنت شمالي صنعاء أسفرت عن مقتل 11 شخصًا وإصابة 17، اتهم الحوثيون التحالف بقيادة السعودية بتنفيذها.'],
 'assets/img/new-market.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2027/01/01/yemeni-army-accuses-the-houthis-of-shelling-worshippers-in-taiz',
 tags=['اليمن','تعز','الحوثيون']))
new.append(art('world-abiy-ahmed-message-egypt-arab-league-jan1','world',
 'آبي أحمد يهاجم الجامعة العربية ويوجه رسالة لمصر: «شريك متكافئ لا تابع»',
 'رئيس الوزراء الإثيوبي كتب بيانًا مطولًا عن علاقات بلاده بالعالم العربي، وانتقد موقف الجامعة من حرب السودان، ودعا القاهرة للتعامل مع أديس أبابا كشريك متكافئ.',
 ['تحدث رئيس الوزراء الإثيوبي آبي أحمد في بيان مطول، الجمعة، عن علاقات بلاده بالعالم العربي، موجّهًا انتقادات لجامعة الدول العربية لموقفها من حرب السودان، كما وجه رسالة إلى قادة مصر دعاهم فيها إلى «التعامل مع إثيوبيا كشريك متكافئ وليس كتابع»، بحسب CNN بالعربية.',
  'وكتب آبي أحمد على منصة إكس إن «العلاقات بين إثيوبيا والعالم العربي ليست وليدة الجغرافيا وحدها، ولا نتاج المصالح السياسية والاقتصادية المعاصرة، بل هي علاقات ضاربة في أعماق التاريخ، نسجتها وشائج الدم والقرابة والتبادل الحضاري والثقافي».',
  '## أزمة السودان',
  'ويأتي البيان بعد يوم من انتقاد الخارجية الإثيوبية لبيان وزير الخارجية البريطاني حول الحرب في السودان، واتهامها إريتريا بإرسال ألوية مسلحة إلى السودان، وردّها على تصريحات قائد الجيش السوداني عبد الفتاح البرهان.'],
 'assets/img/sudan.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2027/01/01/abiy-ahmed-message-to-egypts-leaders-arab-league-sudan',
 tags=['إثيوبيا','مصر','السودان']))
new.append(art('world-us-intel-cuba-china-drones-jan1','world',
 'استخبارات أمريكا: كوبا تعتمد على الصين لتطوير مسيّرات',
 'تقييم استخباراتي أمريكي يقول إن هافانا تتجه إلى بكين لتطوير قدراتها من المسيّرات، في وقت تنفي فيه إيران تزويد كوبا بأسلحة.',
 ['قال تقييم استخباراتي أمريكي إن كوبا تعتمد على الصين لتطوير مسيّراتها، بحسب الجزيرة، في وقت تتصاعد فيه الاتهامات الأمريكية لهافانا بعد الضربة الأمريكية على حوض بناء السفن.',
  'ويأتي التقييم بعد أيام من اتهام واشنطن لكوبا بامتلاك مسيّرات وصواريخ تشكل تهديدًا لأمن الولايات المتحدة، ونفي إيران الجمعة تزويد هافانا بأسلحة أو مسيّرات.',
  '## «ندوب نفسية»',
  'وكان الرئيس الكوبي ميغيل دياز كانيل قال إن الهجوم الأمريكي خلّف «ندوبًا نفسية عميقة» لدى السكان، فيما أعلن الرئيس السابق راؤول كاسترو أن بلاده «ستتجاوز كل العقبات».'],
 'assets/img/new-havana.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2027/1/1/cuba-relying-on-china-to-develop-drones-us-intel-assessment-claims',
 tags=['كوبا','الصين','مسيّرات']))
new.append(art('sports-sundowns-arthur-sales-dies-jan1','sports',
 'وفاة لاعب صنداونز البرازيلي آرثر ساليس عن 24 عامًا بعد إصابة في التدريب',
 'النادي الجنوب أفريقي أعلن وفاة لاعبه بعد إصابة في الرأس خلال حصة تدريبية، ونعى اللاعب في بيان رسمي.',
 ['أعلن نادي ماميلودي صنداونز الجنوب أفريقي، الجمعة، وفاة لاعبه البرازيلي آرثر ساليس عن عمر 24 عامًا، بحسب CNN بالعربية.',
  'وفارق ساليس الحياة بعد فترة وجيزة من تعرضه لإصابة في الرأس خلال حصة تدريبية.',
  '## نعي رسمي',
  'وقال النادي في بيانه: «يتقدم النادي بخالص تعازيه لعائلة اللاعب ومحبيه، وللاعبي النادي والجهاز الفني ومجلس الإدارة والمشجعين»، في واقعة أعادت الجدل حول إجراءات السلامة في التدريبات.'],
 'assets/img/stadium2.jpg','CNN بالعربية',
 'https://arabic.cnn.com/sport/article/2027/01/01/death-of-the-brazilian-player-arthur-sales',
 tags=['جنوب أفريقيا','كرة القدم','وفاة']))
new.append(art('egypt-military-production-local-manufacturing-expo-jan1','egypt',
 'الإنتاج الحربي تعرض منتجاتها المدنية في معرض «تعميق التصنيع المحلي»',
 'المعرض يقام بقاعة المؤتمرات بمدينة نصر من 2 إلى 5 يناير بمشاركة شركات الوزارة، بهدف تعظيم الاستفادة من الإمكانات التصنيعية.',
 ['تشارك وزارة الإنتاج الحربي بمجموعة متنوعة من منتجات شركاتها التابعة في معرض «تعميق التصنيع المحلي»، المقام بقاعة المؤتمرات بمدينة نصر خلال الفترة من 2 إلى 5 يناير، بحسب فيتو.',
  'وقال المهندس عبد العزيز عمر، رئيس قطاعات التسويق والمبيعات بالهيئة القومية للإنتاج الحربي، إن المشاركة تهدف إلى تعظيم الاستفادة من الإمكانات التصنيعية المتاحة وتحقيق قيمة مضافة للاقتصاد القومي.',
  '## منتجات مدنية',
  'وتعرض الشركات منتجات مدنية متنوعة إلى جانب قدراتها الصناعية، في إطار اتجاه الدولة للتوسع في التصنيع المحلي وتقليل الاعتماد على الاستيراد.'],
 'assets/img/cairo.jpg','فيتو',
 'https://www.vetogate.com/5803458',
 tags=['مصر','الإنتاج الحربي','صناعة']))
new.append(art('sports-shehata-opens-ahly-goals-2027-jan1','sports',
 'الشحات يفتتح أهداف الأهلي في 2027.. والفريق إلى ربع نهائي الكأس',
 'هدف من ركلة جزاء في الدقيقة 115 أمام بتروجت، وسفيان بنجديدة يضيف الثاني، ليحسم الأهلي تأهله.',
 ['واصل حسين الشحات، لاعب الأهلي، تسجيل الأهداف مع بداية العام الميلادي الجديد، بعدما هز شباك بتروجت في مواجهة دور الـ16 ببطولة كأس مصر، بحسب فيتو.',
  'وحقق الشحات رقمًا مميزًا بافتتاح التسجيل للأهلي في 2027 من ركلة جزاء في الدقيقة 115، قبل أن يضيف سفيان بنجديدة الهدف الثاني، ليحسم الفريق الأحمر تأهله إلى ربع نهائي كأس مصر.',
  '## عادة سنوية',
  'ولم تكن هذه المرة الأولى التي يسجل فيها الشحات مع بداية العام، إذ كرر ما فعله في العام الماضي بافتتاح أهداف الفريق في أول مباراة.'],
 'assets/img/stadium.jpg','فيتو',
 'https://www.vetogate.com/5803469',
 tags=['الأهلي','كأس مصر','الشحات']))
new.append(art('odd-california-rose-parade-postponed-jan1','odd',
 'لأول مرة منذ 137 عامًا.. عاصفة تؤجل «موكب الورود» في كاليفورنيا',
 'العاصفة المرتقبة دفعت المنظمين لتأجيل موكب رأس السنة الشهير في باسادينا، في سابقة لم تحدث منذ انطلاقه.',
 ['أدى تحذير من عاصفة قوية إلى تأجيل «موكب الورود» التقليدي في مدينة باسادينا بولاية كاليفورنيا، لأول مرة منذ 137 عامًا، بحسب CNN بالعربية.',
  'ويعد الموكب، الذي يقام سنويًا في أول يناير ويجذب مئات الآلاف من المشاهدين، أحد أقدم الفعاليات في الولايات المتحدة وأكثرها مشاهدة على التلفزيون.',
  '## طقس قاسٍ',
  'وتتعرض كاليفورنيا لموجة أمطار وعواصف قوية مع بداية العام، ما دفع السلطات إلى رفع درجات الاستعداد وتحذير السكان من سيول وانهيارات أرضية.'],
 'assets/img/rain.jpg','CNN بالعربية',
 'https://arabic.cnn.com/miscellaneous/video/2027/01/01/v208019-rose-parade-postponed-vrtc',
 tags=['أمريكا','طقس','غرائب']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-kashmir-avalanche-28-dead-dec31':
        a['date']=DATE
        a['title']='كشمير: 72 قتيلًا في انهيارين ثلجيين.. والإنقاذ يتواصل'
        a['summary']='الحصيلة ارتفعت بعد انهيار ثانٍ، وفرق الإنقاذ تواصل البحث في ظروف جوية صعبة مع توقع مزيد من الثلوج.'
        a['body']=a['body']+['## 72 قتيلًا',
          'وارتفعت الحصيلة إلى 72 قتيلًا في انهيارين ثلجيين منفصلين في كشمير الخاضعة للإدارة الهندية، بحسب الجزيرة، فيما تتواصل عمليات الإنقاذ.',
          'وقال مسؤولون إن عمليات انتشال الجثث تواجه صعوبات بسبب الثلوج الكثيفة التي قطعت الطرق ومنعت هبوط المروحيات، مع توقع مزيد من التساقط في الأيام المقبلة.']
    if a['id']=='world-iran-hosts-regional-foreign-ministers-jan1':
        a['date']=DATE
        a['body']=a['body']+['## أجندة الاجتماع',
          'ونقلت CNN بالعربية عن وكالة «تسنيم» الإيرانية أن الاجتماع السداسي سيبحث «التهديدات والتحديات الأمنية» في المنطقة وسبل بناء الثقة، مع ربط ذلك بمسار المفاوضات مع واشنطن، في وقت تتحدث فيه تقارير عن تنسيق بين الدول المدعوة وواشنطن.']
for a in d['articles']:
    if a['id']!='world-british-embassy-withdraws-staff-tehran-jan1': a['featured']=False

d['breaking_ticker']=['بريطانيا تسحب موظفيها من سفارتها في طهران','مقذوف يسقط قرب ناقلة نفط في خليج عمان','كشمير: 72 قتيلًا في انهيارين ثلجيين','الجيش اليمني يتهم الحوثيين بقصف مصلين في تعز']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=json.load(open('/tmp/banks1n.json',encoding='utf-8'))
buys=[b['buy'] for b in banks]; sells=[b['sell'] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'1 يناير 2027 | آخر مراجعة 9:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'31 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.2589,'sell':53.3589},
   {'code':'EUR','name':'اليورو','buy':56.2147,'sell':56.6137},
   {'code':'SAR','name':'الريال السعودي','buy':14.1865,'sell':14.2139},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.4985,'sell':14.5305},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':67.4364,'sell':67.9258}],
 'gold_rates':[{'label':'عيار 24','price':6400},{'label':'عيار 21','price':5600},{'label':'عيار 18','price':4800},{'label':'الجنيه الذهب','price':44800}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك (معظمها 1 يناير 21:12 م، وصفوف قليلة بأحدث إغلاق متاح). في فرق واضح بين بنوك مصرية عند 53.83/53.93 وبنوك خليجية عند 53.20–53.42.',
   'updated_date':'01/01/2027','updated_time':'21:14',
   'buy_min':min(buys),'buy_max':max(buys),'sell_min':min(sells),'sell_max':max(sells),
   'typical':{'buy':pair[0],'sell':pair[1],'banks':num},'banks_count':len(banks),
   'banks':[{'name':b['name'],'buy':b['buy'],'sell':b['sell'],'time':b['time']} for b in banks]}}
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
    print('video',vid,th,'OK' if ok else 'FAIL',title[:34])
    if ok and len(items)<4: items.append({'title':title,'source':'الجزيرة','url':url,'thumb':'https://i.ytimg.com/vi/%s/hqdefault.jpg'%vid})
old=json.load(open('data/videos.json',encoding='utf-8')).get('items',[])
if len(items)<3:
    have={i['url'] for i in items}
    for o in old:
        if o['url'] not in have and len(items)<4: items.append(o)
json.dump({'updated':DATE,'note':'فيديوهات من قنوات المصدر، بنعرضها كلينك مع اسم القناة. مفيش تحميل ولا إعادة رفع لأي فيديو مش بتاعنا.','items':items},
          open('data/videos.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('videos:',len(items))
