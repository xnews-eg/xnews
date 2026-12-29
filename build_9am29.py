# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-29T09:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-unsc-emergency-cuba-meeting-dec29','world',
 'مجلس الأمن يعقد اجتماعًا طارئًا اليوم بشأن الضربات الأمريكية على كوبا',
 'روسيا والصين طلبتا الجلسة، ومن المقرر أن تبدأ الثالثة عصرًا بتوقيت غرينتش، فيما تظاهر آلاف في هافانا أمام السفارة الأمريكية رفضًا للضربات.',
 ['يعقد مجلس الأمن الدولي اجتماعًا طارئًا، اليوم الثلاثاء، عند الساعة 15:00 بتوقيت غرينتش لبحث الضربات الأمريكية على كوبا، بحسب ما أفادت البعثة الروسية لدى الأمم المتحدة نقلًا عن بي بي سي عربي.',
  'وكانت روسيا والصين قد طلبتا عقد الاجتماع الطارئ لبحث الهجوم الذي قالت واشنطن إنه استهدف منشأة عسكرية، وردّت كوبا بقطع علاقاتها الدبلوماسية مع الولايات المتحدة.',
  '## تظاهرة في هافانا',
  'وفي العاصمة الكوبية، شارك الرئيس ميغيل دياز كانيل مع زوجته بزي عسكري في تظاهرة ضمّت آلاف الأشخاص أمام السفارة الأمريكية، أكد خلالها أن الشعب الكوبي «لن يستسلم»، وقال: «نحن لا نتحاور تحت الضغط أو الإكراه أو الترهيب».',
  'وبدأت الضربات قبل الثالثة صباحًا بقليل بتوقيت كوبا (07:00 بتوقيت غرينتش) واستهدفت أربعة مستودعات في هافانا، بحسب بي بي سي.',
  'ومن المتوقع أن يُبث الاجتماع مباشرة، وسط ترقب لموقف الدول دائمة العضوية، خاصة الولايات المتحدة التي تملك حق النقض.'],
 'assets/img/new-havana.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/ckeddl1jen8qo',
 featured=True,breaking=True,tags=['كوبا','مجلس الأمن','أمريكا']))
new.append(art('economy-qatar-gas-carrier-hormuz-hit-dec29','economy',
 'ناقلة غاز قطرية تصاب بـ«أجسام مجهولة» في مضيق هرمز.. رابع حادث هذا الشهر',
 'شركة «ناقلات» قالت إن الناقلة «بو سمرة» تعرضت لأضرار دون إصابات بين الطاقم، وإنها تنسّق مع الجهات البحرية وتقيّم أي أثر بيئي محتمل.',
 ['أعلنت شركة قطر لنقل الغاز المحدودة «ناقلات»، الثلاثاء، أن ناقلتها للغاز الطبيعي المسال «بو سمرة» تعرّضت للإصابة بـ«عدة أجسام مجهولة» أثناء إبحارها في مضيق هرمز، الاثنين، بحسب CNN بالعربية.',
  'وقالت الشركة إن الحادث أسفر عن أضرار بالسفينة دون وقوع إصابات بين أفراد الطاقم، وإن تقييم أي تلوث أو أثر بيئي محتمل جارٍ، وإنها تنسّق مع الجهات البحرية والأمنية المعنية.',
  '## رابع حادث',
  'وهذا هو الحادث الرابع الذي تتعرض له ناقلة غاز قطرية في مياه الخليج هذا الشهر، بحسب الجزيرة، بعد إصابة الناقلة «الشمال» في 22 ديسمبر/كانون الأول أثناء عبورها الخليج.',
  'وعلى خلفية حادث «الشمال»، قدّمت قطر خطابين رسميين متطابقين إلى الأمم المتحدة، أدانت فيهما استهداف إيران للناقلة بـ«الفعل العدائي»، وطلبت تعميمهما كوثيقتين رسميتين لمجلس الأمن.'],
 'assets/img/hormuz.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2026/12/29/qatar-liquefied-natural-gas-struck-the-strait-of-hormuz',
 tags=['قطر','هرمز','ملاحة']))
new.append(art('world-us-east-coast-storm-three-dead-dec29','world',
 'عاصفة ثلجية تقتل 3 على الساحل الشرقي الأمريكي وتحتجز سائقين',
 'سقوط أشجار على سيارات وطرق في فرجينيا ونيويورك، وانقطاع كهرباء واسع، وثلوج تعطّل حركة المرور مع بدء موجة برد.',
 ['قتل ثلاثة أشخاص على الأقل في عاصفة ضربت الساحل الشرقي للولايات المتحدة، بعد سقوط أشجار على سيارات، اثنان في فرجينيا وواحد في نيويورك، بحسب الجزيرة.',
  'وتسببت العاصفة في إسقاط أشجار وخطوط كهرباء، واحتجاز سائقين على طرق سريعة غطتها الثلوج، في وقت أعلنت فيه عدة ولايات حالة طوارئ.',
  '## موجة برد',
  'ويأتي ذلك مع موجة برد واسعة تضرب شمال شرق البلاد، وتوقعات بمزيد من الثلوج والرياح القوية، ما دفع السلطات إلى تحذير السكان من السفر غير الضروري.'],
 'assets/img/rain.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/29/storm-kills-at-least-three-on-us-east-coast-strands-drivers-in-heavy-snow',
 tags=['أمريكا','طقس','عاصفة']))
new.append(art('world-germany-leverkusen-building-collapse-dec29','world',
 'انهيار مبنى سكني في ليفركوزن الألمانية: قتيلان و10 مفقودين',
 'المبنى المكوّن من أربعة طوابق انهار قبل الفجر الاثنين، وسمع السكان دوي انفجارات، وانتشلت فرق الإنقاذ ثلاثة أحياء من تحت الأنقاض.',
 ['انهار مبنى سكني من أربعة طوابق في حي ألكنرات بمدينة ليفركوزن غربي ألمانيا، في الساعة 3:33 فجر الاثنين (02:33 بتوقيت غرينتش)، بحسب الجزيرة.',
  'وانتشلت فرق الإنقاذ ثلاثة أشخاص أحياء ونقلتهم إلى المستشفى، وتمكن رابع من تحرير نفسه، فيما قال الدفاع المدني إنه يعتقد أن 16 شخصًا كانوا داخل المبنى، وإن 10 ما زالوا في عداد المفقودين.',
  '## اتصال بالمحتجزين',
  'ونقلت رويترز عن متحدث باسم الإطفاء أن عمال الإنقاذ تمكنوا من إقامة اتصال صوتي مع بعض المحتجزين تحت الأنقاض، فيما عمل نحو 300 من عناصر الطوارئ في الموقع.',
  'وقال سكان إنهم سمعوا دوي انفجارات مع الانهيار، ولم تُعلن السلطات بعد سببًا رسميًا للحادث.'],
 'assets/img/stock.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/29/at-least-two-dead-several-missing-in-western-germany-building-collapse',
 tags=['ألمانيا','انهيار','كوارث']))
new.append(art('world-sudan-gadarif-displacement-ethiopia-dec29','world',
 'آلاف يفرون من اشتباكات القضارف شرقي السودان مع تصاعد التوتر مع إثيوبيا',
 'المنظمة الدولية للهجرة أحصت نزوح 3550 شخصًا خلال 48 ساعة، مع اتهامات متزايدة لإثيوبيا بدعم قوات الدعم السريع، وتحذيرات أممية من «عواقب مدمرة».',
 ['يواصل آلاف الأشخاص الفرار من القتال في ولاية القضارف شرقي السودان خلال الـ48 ساعة الماضية، وسط اتهامات متصاعدة لإثيوبيا بدعم قوات الدعم السريع، بحسب الجزيرة.',
  'وقالت المنظمة الدولية للهجرة الاثنين إن 3550 شخصًا إضافيًا نزحوا خلال يومين من بلدتين وقرى محيطة بهما، ليرتفع إجمالي النازحين من منطقة باسوندا إلى 8300 شخص منذ 5 ديسمبر/كانون الأول.',
  '## إغلاق المعبر',
  'واندلعت اشتباكات عنيفة الجمعة بين الجيش السوداني وقوات الدعم السريع قرب القلابات، ما أدى إلى إغلاق المعبر الحدودي مع إثيوبيا، وقال الجيش إنه صدّ الهجوم.',
  'وحذر الأمين العام للأمم المتحدة من «عواقب مدمرة» إذا لم توقف السودان وإثيوبيا والقوى الإقليمية الأعمال العدائية.'],
 'assets/img/sudan.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/29/thousands-flee-sudan-border-fighting-as-ethiopia-tensions-rise',
 tags=['السودان','إثيوبيا','نزوح']))
new.append(art('world-libya-saddam-haftar-oath-dec29','world',
 'صدّام حفتر يؤدي اليمين قائدًا للجيش في شرق ليبيا خلفًا لوالده',
 'قائد القوات المسلحة في شرق ليبيا الجديد تعهّد في كلمته بدعم المبادرات الأمريكية لتوحيد السلطة التنفيذية وإنهاء الانقسام السياسي.',
 ['أدّى صدّام حفتر اليمين قائدًا عامًا للجيش الوطني في شرق ليبيا، خلفًا لوالده خليفة حفتر، بحسب الجزيرة.',
  'وتعهّد حفتر في كلمته بمواصلة دعم المبادرات الأمريكية «لتوحيد السلطة التنفيذية» وإنهاء الانقسام السياسي في البلاد.',
  '## انقسام مستمر',
  'وتعيش ليبيا منذ سنوات انقسامًا بين حكومتين، إحداهما في طرابلس معترف بها دوليًا والأخرى في الشرق، وسط مساعٍ أممية متكررة لتوحيد المؤسسات قبل انتخابات مؤجلة.'],
 'assets/img/stock.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/29/eastern-libyas-new-military-commander-saddam-haftar-takes-oath',
 tags=['ليبيا','حفتر','جيش']))
new.append(art('world-yemenis-saudi-arabia-houthi-attacks-anger-dec29','world',
 'اليمنيون في السعودية: غضب من هجمات الحوثيين وخوف على مصير الوطن الأم',
 'أفراد من أكبر جالية يمنية في الخارج يحكون عن قلق يومي بعد استهداف مطار الرياض ومدن سعودية، وعن انقسام المشاعر بين الغضب من الهجمات والخوف على الأهل.',
 ['مع تصاعد الضربات والضربات المضادة بين الحوثيين والتحالف الذي تقوده السعودية، تتأثر حياة الجالية اليمنية في السعودية، وهي أكبر جالية يمنية في الخارج، بحسب بي بي سي عربي.',
  'وتقول منى، التي وصلت إلى الرياض قبل نحو عام، إنها كانت عائدة من رحلة إلى إحدى الدول الأوروبية حين «ضُرب المطار»، وإن حالة الهلع التي سادت لم تكن عادية «لأن الناس في هذه العاصمة الكبيرة لم يعتادوا الحروب».',
  '## بين الغضب والخوف',
  'ويصف يمنيون آخرون انقسام المشاعر: غضب من استهداف مدن سعودية تستضيفهم، وخوف في الوقت نفسه على الأهل في الداخل الذين يعيشون تحت القصف.',
  'ويأتي ذلك بعد هجمات الحوثيين على محطة كهرباء في جدة ومسيّرات أسقطتها السعودية، في تصعيد يهدد بضغط أكبر على العلاقات بين البلدين.'],
 'assets/img/riyadh-skyline.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/c63ee3x3ypdqo',
 tags=['اليمن','السعودية','الحوثيون']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-us-strike-cuba-havana-dec28':
        a['date']=DATE
        a['body']=a['body']+['## مجلس الأمن وتظاهرة هافانا',
          'وأعلنت البعثة الروسية لدى الأمم المتحدة أن مجلس الأمن يعقد اجتماعًا طارئًا اليوم الثلاثاء عند الساعة 15:00 بتوقيت غرينتش لبحث الضربات، بعد طلب روسي صيني.',
          'وفي هافانا، شارك الرئيس ميغيل دياز كانيل بزي عسكري في تظاهرة ضمّت آلاف الأشخاص أمام السفارة الأمريكية، وقال: «نحن لا نتحاور تحت الضغط أو الإكراه أو الترهيب».']
    if a['id']=='world-california-sikh-temple-shooting-dec28':
        a['date']=DATE
        a['title']='قتيل و5 مصابين في إطلاق نار بمعبد سيخي في كاليفورنيا'
        a['summary']='الشرطة قالت إن الحادث وقع خلال تجمع كبير في معبد بمنطقة فرينش كامب، مساء الأحد، وإن التحقيقات الأولية تتجه إلى أنه «حادث مستهدف».'
        a['body']=['قتل رجل وأصيب خمسة آخرون في إطلاق نار وقع خلال تجمع كبير في معبد للسيخ بمنطقة فرينش كامب في وادي كاليفورنيا الأوسط، مساء الأحد، بحسب الشرطة نقلًا عن CNN بالعربية.',
          'وكانت السلطات أعلنت في وقت سابق إصابة ستة أشخاص وتوقيف مشتبه به واحد، ووصفت الحادث بأنه «مستهدف» وليس هجومًا عشوائيًا.',
          '## تحقيقات أولية',
          'وتواصل الشرطة التحقيق في الدافع، فيما لم تعلن أسماء الضحايا، في وقت تضم فيه المقاطعة واحدة من أكبر الجاليات السيخية في الولايات المتحدة.']
for a in d['articles']:
    if a['id']!='world-unsc-emergency-cuba-meeting-dec29': a['featured']=False

d['breaking_ticker']=['مجلس الأمن يعقد اجتماعًا طارئًا اليوم بشأن كوبا','ناقلة غاز قطرية تصاب بأجسام مجهولة في هرمز','عاصفة تقتل 3 على الساحل الشرقي الأمريكي','انهيار مبنى في ليفركوزن: قتيلان و10 مفقودين']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks29m.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'29 ديسمبر 2026 | آخر مراجعة 9:00 ص',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'28 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.8320,'sell':53.9320},
   {'code':'EUR','name':'اليورو','buy':57.4334,'sell':57.7666},
   {'code':'SAR','name':'الريال السعودي','buy':14.3437,'sell':14.3742},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.6557,'sell':14.6858},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':68.6466,'sell':69.0114}],
 'gold_rates':[{'label':'عيار 24','price':6400},{'label':'عيار 21','price':5600},{'label':'عيار 18','price':4800},{'label':'الجنيه الذهب','price':44800}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك.',
   'updated_date':'29/12/2026','updated_time':'08:51',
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
