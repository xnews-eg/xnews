# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2027-01-02T17:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-trump-total-victory-iran-jan2','world',
 'ترامب: الضربات على إيران مستمرة حتى «النصر الكامل»',
 'الرئيس الأمريكي قال في مؤتمر صحفي بـ«مار-أيه-لاغو» إن ضربات الليلة الماضية «تقزم» الضربات الأولى وعملية «الغضب الملحمي» في فبراير.',
 ['قال الرئيس الأمريكي دونالد ترامب إن الولايات المتحدة وإسرائيل ستواصلان العمليات العسكرية ضد إيران حتى تحقيق ما وصفه بـ«النصر الكامل»، بحسب الجزيرة.',
  'وعقد ترامب مؤتمرًا صحفيًا في منتجعه «مار-أيه-لاغو» بفلوريدا إلى جانب مسؤولين عسكريين واستخباريين كبار، بعد الضربات الأمريكية والإسرائيلية الجديدة على إيران.',
  '## «تقزم» الضربات الأولى',
  'وقال ترامب: «ضربة الليلة الماضية تقزمت ضرباتنا الافتتاحية وعملية +الغضب الملحمي+ التي ألحقت بهم أضرارًا بالغة ودائمة، ما جعل العملية أسهل بكثير»، في إشارة إلى الضربات التي بدأت بها الحرب في فبراير 2026.',
  'ويأتي ذلك فيما تتواصل المواجهات وردود إيران على دول المنطقة، وسط دعوات دولية لخفض التصعيد.'],
 'assets/img/pentagon.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2027/1/2/trump-touts-scale-of-iran-strikes-during-mar-a-lago-press-conference',
 featured=True,breaking=True,tags=['أمريكا','إيران','ترامب']))
new.append(art('world-karbala-religious-site-strike-jan2','world',
 'ضربة على موقع ديني في كربلاء تقتل 11 مصليًا',
 'الضربة جاءت فيما كان المصلون يحيون ذكرى وفاة الإمام موسى الكاظم، ضمن موجة ضربات أوسع استهدفت مواقع للحشد الشعبي في العراق.',
 ['أفادت الجزيرة بأن ضربة نسبت إلى الولايات المتحدة وإسرائيل استهدفت موقعًا دينيًا في مدينة كربلاء العراقية، فيما كان المصلون مجتمعين لإحياء ذكرى وفاة الإمام موسى الكاظم، ما أسفر عن مقتل 11 شخصًا وإصابة آخرين.',
  'وكانت الضربة جزءًا من موجة أوسع من الضربات الليلية في أنحاء العراق، استهدفت أيضًا مواقع مرتبطة بقوات الحشد الشعبي.',
  '## ردود عراقية',
  'وأثار استهداف الموقع الديني موجة إدانة عراقية، فيما علّق زعيم التيار الصدري مقتدى الصدر على الهجمات التي طالت مواقع الجيش والحشد الشعبي، بحسب CNN بالعربية.'],
 'assets/img/baghdad.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2027/1/2/us-israeli-strikes-hit-karbala-religious-site-killing-11-worshippers',
 breaking=True,tags=['العراق','كربلاء','ضربات']))
new.append(art('world-us-embassy-baghdad-drones-jan2','world',
 'سفارة أمريكا في بغداد تُستهدف بـ5 مسيّرات إيرانية.. ومثلها في الرياض والدوحة',
 'الجزيرة نقلت عن مصادر أن السفارة تعرضت لخمس هجمات بمسيّرات، وأن هجمات مماثلة استهدفت سفارات أمريكا في الرياض والدوحة، دون إصابات معلنة.',
 ['قالت الجزيرة إن سفارة الولايات المتحدة في بغداد تعرضت لخمس هجمات بطائرات مسيّرة إيرانية، في رد على موجة الضربات الأمريكية الإسرائيلية الجديدة على إيران.',
  'وأظهرت لقطات تصاعد الدخان واللهب من السفارة بعد الهجمات، فيما ذكرت الجزيرة أن هجمات مماثلة استهدفت سفارات أمريكا في الرياض والدوحة، دون أن تُعلن أي إصابات.',
  '## رد إيراني واسع',
  'ويأتي استهداف البعثات الدبلوماسية ضمن رد إيراني واسع على دول المنطقة شمل الكويت وقطر والسعودية والإمارات والبحرين والأردن والعراق.'],
 'assets/img/new-market.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2027/1/2/iraqs-us-embassy-targeted-in-iranian-drone-attacks',
 tags=['العراق','سفارة','مسيّرات']))
new.append(art('world-qatar-condemns-drone-school-doha-jan2','world',
 'قطر تدين هجوم مسيّرة إيرانية على مدرسة في الدوحة',
 'الخارجية القطرية وصفت الهجوم على مدرسة لطلاب ذوي صعوبات التعلم بأنه «انتهاك صارخ للقانون الدولي».',
 ['دانت وزارة الخارجية القطرية، السبت، هجوم طائرة مسيّرة إيرانية على مدرسة لطلاب ذوي صعوبات التعلم في الدوحة، ووصفته بأنه «انتهاك صارخ للقانون الدولي»، بحسب الجزيرة.',
  'وأكدت الوزارة في بيانها رفض قطر الكامل لاستهداف المدنيين والمنشآت المدنية، ودعت إلى وقف التصعيد فورًا وحماية الأبرياء.',
  '## تطور خطير',
  'ويعد استهداف منشأة تعليمية في العاصمة القطرية تطورًا خطيرًا في الرد الإيراني، بعد ساعات من إعلان الدوحة اعتراض صواريخ ومسيّرات إيرانية في مجالها الجوي.'],
 'assets/img/doha.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2027/1/2/qatar-condemns-iranian-drone-attack-on-learning-disabilities-school-in-doha',
 tags=['قطر','مسيّرات','تصعيد']))
new.append(art('world-israel-us-assess-khamenei-jan2','world',
 'إسرائيل وأمريكا يحاولان التأكد من مقتل خامنئي.. وعراقجي يوضح',
 'الجيش الإسرائيلي يقول إن المرشد الأعلى ومسؤولين كبارًا استُهدفوا ليلًا، والاستخبارات الأمريكية والإسرائيلية تعمل على تقييم النتائج، وعراقجي يؤكد أنه على قيد الحياة.',
 ['قال الجيش الإسرائيلي، السبت، إن المرشد الأعلى الإيراني مجتبى خامنئي ومسؤولين كبارًا آخرين تم استهدافهم خلال الليل، فيما تعمل أجهزة الاستخبارات في إسرائيل والولايات المتحدة على التأكد من نجاح الضربات في تحقيق أهدافها، بحسب CNN بالعربية.',
  'وفي المقابل، نقلت صحيفة «الجارديان» عن وزير الخارجية الإيراني عباس عراقجي إبلاغه قادة المنطقة بأن خامنئي لا يزال على قيد الحياة، دون تأكيد مستقل أو تفاصيل عن مكان وجوده، وسط تعتيم رسمي إيراني.',
  '## مصير غامض',
  'وقال الرئيس الأمريكي دونالد ترامب إنه يعتقد أن الضربات قتلته، فيما لم يصدر أي تأكيد رسمي من طهران، ما يجعل مصير المرشد أكبر أسئلة المشهد بعد الضربات.'],
 'assets/img/tehran-skyline.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2027/01/02/israel-us-still-assessing-whether-strikes-killed-irans-supreme-leader',
 tags=['إيران','خامنئي','إسرائيل']))
new.append(art('world-netanyahu-informed-attack-plans-jan2','world',
 'مسؤول إسرائيلي: نتنياهو أُبلغ بخطط الهجوم على إيران قبل ساعات من الضربات',
 'زعيم المعارضة الإسرائيلي أعلن دعمه «الكامل» للعملية، بعد أن كان يضغط على واشنطن لمهاجمة إيران قبل الانتخابات.',
 ['قال مسؤول إسرائيلي لشبكة CNN إنه تم إبلاغ رئيس الوزراء الإسرائيلي السابق بنيامين نتنياهو بخطط إسرائيل لشن هجوم جديد على إيران قبل ساعات من بدء الضربات.',
  'ويُعرف نتنياهو، زعيم المعارضة الحالي، بأنه من الصقور ضد إيران، وكان يضغط على الولايات المتحدة لمهاجمتها في الأسابيع المحيطة بالانتخابات الإسرائيلية في أكتوبر الماضي، قبل أن يشكل غادي آيزنكوت ائتلافًا حكوميًا ليحل محله.',
  '## «دعم كامل»',
  'وقال نتنياهو أمام الكنيست الأربعاء إنه وحزبه «الليكود» سيقدمان «دعمًا كاملًا» لهذه العملية، مع استمرار معارضته لحكومة آيزنكوت على «كافة الأصعدة».'],
 'assets/img/parliament.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2027/01/02/israeli-official-netanyahu-was-informed-of-plans-attack-iran',
 tags=['إسرائيل','نتنياهو','إيران']))
new.append(art('sports-saudi-league-matches-postponed-jan2','sports',
 'تأجيل مباراتين في الدوري السعودي لظروف أمنية طارئة',
 'رابطة الدوري أرجأت مباراتين من الجولة الـ17 إلى موعد لاحق بسبب التوترات في الشرق الأوسط.',
 ['أعلنت رابطة الدوري السعودي عبر موقعها الرسمي تأجيل مباراتين ضمن منافسات الجولة الـ17 من موسم 2026/2027 إلى موعد لاحق، بسبب ظروف أمنية طارئة في منطقة الشرق الأوسط، بحسب CNN بالعربية.',
  'وجاء القرار بعد تجدد الهجمات بين أمريكا وإسرائيل من جهة وإيران من جهة أخرى، وما تبعها من إطلاق صواريخ ومسيّرات على دول المنطقة.',
  '## تأجيل غير مسبوق',
  'وكان من المقرر أن تُقام المباراتان مساء السبت، ليُضاف التأجيل إلى سلسلة إجراءات احترازية اتخذتها دول المنطقة، من بينها إغلاق مجال جوي وتعديل رحلات.'],
 'assets/img/stadium.jpg','CNN بالعربية',
 'https://arabic.cnn.com/sport/article/2027/01/02/two-matches-in-the-saudi-league-postponed',
 tags=['السعودية','الدوري','تأجيل']))
new.append(art('sports-brighton-beat-manchester-united-jan2','sports',
 'برايتون يهزم مانشستر يونايتد 4-2 ويقفز للمركز الثاني',
 'يونايتد، المتعافي مؤخرًا، يعود لمعاناته الدفاعية بعد فوزين متتاليين، وبرايتون يستفيد ويصعد في جدول البريميرليج.',
 ['أسقط برايتون نظيره مانشستر يونايتد 4-2 في مباراة متقلبة على أرضه، ليصعد إلى المركز الثاني في جدول الدوري الإنجليزي الممتاز، بحسب الجزيرة.',
  'وكان فريق المدرب ماوريسيو بوكيتينو، الذي كان في القاع في عيد الميلاد، قد فاز في مباراتيه السابقتين ليبتعد عن منطقة الهبوط، قبل أن تعود مشاكله الدفاعية للظهور مجددًا.',
  '## مباراة متقلبة',
  'وشهد اللقاء تبادلًا في السيطرة والأهداف، قبل أن يحسم برايتون النتيجة في الشوط الثاني ليحقق فوزًا مهمًا في مسعاه للمربع الذهبي.'],
 'assets/img/stadium2.jpg','الجزيرة',
 'https://www.aljazeera.com/sports/2027/1/2/brighton-beat-manchester-united-4-2-to-move-second-in-premier-league',
 tags=['البريميرليج','برايتون','مانشستر يونايتد']))
new.append(art('odd-dog-fighting-bets-arrests-jan2','odd',
 'ضبط 7 أشخاص لتنظيم رهانات على شراسة الكلاب في سوق بالخليفة',
 'الأمن كشف ملابسات منشور وفيديو متداول عن تربية وحيازة كلاب شرسة دون ترخيص وتنظيم رهانات مالية على شراستها.',
 ['كشفت الأجهزة الأمنية ملابسات منشور مدعوم بمقطع فيديو متداول على مواقع التواصل، تضمن شكوى من قيام مجموعة بتربية وحيازة كلاب شرسة دون ترخيص، وتنظيم رهانات على شراستها داخل أحد الأسواق بالقاهرة مقابل مكاسب مالية، بحسب فيتو.',
  'وبالفحص، تم ضبط 7 أشخاص متهمين بتنظيم الرهانات والتحريض على القتال بين الكلاب، واتخاذ الإجراءات القانونية حيالهم.',
  '## خطر على المواطنين',
  'وأشار البيان إلى أن حيازة الكلاب الشرسة دون ترخيص وتنظيم هذه الأنشطة يعرض حياة المواطنين للخطر، في وقت تتزايد فيه مطالب بتشديد الرقابة على الأسواق العشوائية.'],
 'assets/img/phone.jpg','فيتو',
 'https://www.vetogate.com/5804036',
 tags=['مصر','الخليفة','غرائب']))
new.append(art('egypt-qatar-embassy-cairo-notice-jan2','egypt',
 'سفارة قطر بالقاهرة تنوّه لمواطنيها بمتابعة رحلاتهم قبل التوجه للمطارات',
 'التنويه يأتي «في ضوء التطورات الراهنة» التي قد تؤثر على حركة الملاحة الجوية في المنطقة.',
 ['أهابت سفارة دولة قطر لدى مصر بالمواطنين القطريين المتواجدين على الأراضي المصرية بضرورة التواصل مع شركات الطيران المعنية للتأكد من مواعيد رحلاتهم قبل التوجه إلى المطارات، بحسب فيتو.',
  'ودعت السفارة مواطنيها إلى متابعة أي مستجدات أو تعديلات قد تطرأ على جداول الرحلات، وذلك «في ضوء التطورات الراهنة التي قد تؤثر على حركة الملاحة الجوية».',
  '## تعطل إقليمي',
  'ويأتي التنويه بعد إغلاق العراق مجاله الجوي 24 ساعة وتأخيرات وإلغاءات واسعة في مطارات الخليج، وتعديل رحلات شركات بينها آيركايرو المصرية.'],
 'assets/img/cairo.jpg','فيتو',
 'https://www.vetogate.com/5804020',
 tags=['مصر','قطر','طيران']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-us-israel-new-strikes-iran-jan2':
        a['date']=DATE
        a['body']=a['body']+['## «النصر الكامل»',
          'وفي مؤتمر صحفي بـ«مار-أيه-لاغو»، قال ترامب إن الولايات المتحدة وإسرائيل ستواصلان العمليات حتى تحقيق «النصر الكامل»، وإن «ضربة الليلة الماضية تقزمت ضرباتنا الافتتاحية وعملية الغضب الملحمي».',
          'وفي العراق، استهدفت موجة ضربات مواقع مرتبطة بالحشد الشعبي وموقعًا دينيًا في كربلاء أسفر عن مقتل 11 مصليًا، فيما تعرضت سفارة أمريكا في بغداد لخمس هجمات بمسيّرات، ومثلها سفارات واشنطن في الرياض والدوحة دون إصابات معلنة.']
for a in d['articles']:
    if a['id']!='world-trump-total-victory-iran-jan2': a['featured']=False

d['breaking_ticker']=['ترامب: الضربات مستمرة حتى «النصر الكامل»','كربلاء: 11 قتيلًا في ضربة على موقع ديني','سفارة أمريكا ببغداد تُستهدف بـ5 مسيّرات','قطر تدين هجوم مسيّرة على مدرسة بالدوحة']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=json.load(open('/tmp/banks2e.json',encoding='utf-8'))
buys=[b['buy'] for b in banks]; sells=[b['sell'] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'2 يناير 2027 | آخر مراجعة 5:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'31 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.2589,'sell':53.3589},
   {'code':'EUR','name':'اليورو','buy':56.2147,'sell':56.6137},
   {'code':'SAR','name':'الريال السعودي','buy':14.1865,'sell':14.2139},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.4985,'sell':14.5305},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':67.4364,'sell':67.9258}],
 'gold_rates':[{'label':'عيار 24','price':6429},{'label':'عيار 21','price':5625},{'label':'عيار 18','price':4821},{'label':'الجنيه الذهب','price':45000}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك (معظمها 2 يناير 16:42 م، وصفوف قليلة بأحدث إغلاق متاح). في فرق واضح بين بنوك مصرية عند 53.83/53.93 وبنوك خليجية عند 53.20–53.42.',
   'updated_date':'02/01/2027','updated_time':'16:43',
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
    print('video',vid,th,'OK' if ok else 'FAIL',title[:30])
    if ok and len(items)<4: items.append({'title':title,'source':'الجزيرة','url':url,'thumb':'https://i.ytimg.com/vi/%s/hqdefault.jpg'%vid})
old=json.load(open('data/videos.json',encoding='utf-8')).get('items',[])
if len(items)<3:
    have={i['url'] for i in items}
    for o in old:
        if o['url'] not in have and len(items)<4: items.append(o)
json.dump({'updated':DATE,'note':'فيديوهات من قنوات المصدر، بنعرضها كلينك مع اسم القناة. مفيش تحميل ولا إعادة رفع لأي فيديو مش بتاعنا.','items':items},
          open('data/videos.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('videos:',len(items))
