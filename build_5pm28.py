# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-28T17:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-iran-us-letter-direct-talks-dec28','world',
 'إيران تقول إن أمريكا أرسلت «رسالة» للمحادثات المباشرة.. وتقلل من شأنها',
 'طهران أقرّت بتلقي مقترح أمريكي قبل ثلاثة أسابيع، لكنها قالت إن شروطها لاستئناف المفاوضات لم تتغير، ووصفت تسريب الأمر بأنه «حرب نفسية».',
 ['أقرّت إيران بأنها تلقّت رسالة أمريكية تقترح محادثات مباشرة قبل نحو ثلاثة أسابيع، لكنها قلّلت من أهميتها، بحسب ما قالته وزارة الخارجية الإيرانية لشبكة CNN الاثنين.',
  'وقالت الوزارة: «ما أرسله الأمريكيون قبل ثلاثة أسابيع كان رسالة وليس خطابًا، وقد نُقلت عبر وسطاء»، وأضافت أن «توقيت نشر هذه التقارير يندرج ضمن الحرب المعرفية والنفسية التي تشنها الولايات المتحدة ضد إيران، ولا يعكس تطورًا دبلوماسيًا مهمًا».',
  '## مضمون الرسالة',
  'وجاء البيان بعد تقرير لموقع «أكسيوس» الأحد بأن نائب الرئيس جيه دي فانس ووزير الخزانة سكوت بيسنت أرسلا رسالة مكتوبة مؤرخة في 5 ديسمبر/كانون الأول، اقترحا فيها محادثات مباشرة «في غضون أيام» لـ«تجنب التصعيد».',
  'وتشير الرسالة، بحسب «أكسيوس»، إلى أن واشنطن تريد التفاوض على برنامج إيران النووي وبرنامجها الصاروخي، في وقت تتواصل فيه التهديدات الأمريكية والتحذيرات من عمل عسكري.'],
 'assets/img/tehran-skyline.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2026/12/28/iran-acknowledges-us-outreach-direct-talks-sees-diplomatic-progress',
 tags=['إيران','أمريكا','مفاوضات']))
new.append(art('world-california-sikh-temple-shooting-dec28','world',
 'إطلاق نار في معبد سيخي بكاليفورنيا.. 6 مصابين ومشتبه به موقوف',
 'الشرطة قالت إن الحادث «مستهدف» وليس هجومًا عشوائيًا، بعدما أصيب ستة أشخاص داخل معبد للسيخ في مقاطعة سان جواكين.',
 ['أصيب ستة أشخاص بإطلاق نار داخل معبد للسيخ في مقاطعة سان جواكين بولاية كاليفورنيا، بحسب الجزيرة.',
  'وأوقفت السلطات مشتبهًا به واحدًا، ووصفت الحادث بأنه «مستهدف» وليس هجومًا عشوائيًا، من دون أن تعلن حتى الآن تفاصيل الدافع.',
  '## تجمعات سيخية',
  'وتضم المقاطعة واحدة من أكبر الجاليات السيخية في الولايات المتحدة، وقد شهدت في عام 2012 هجومًا على معبد في أوك كريك أسفر عن مقتل ستة أشخاص.'],
 'assets/img/milwaukee.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/28/sikh-temple-shooting-in-california-leaves-multiple-injured',
 tags=['أمريكا','إطلاق نار','سيخ']))
new.append(art('economy-china-ai-chip-countermeasures-dec28','economy',
 'الصين تحذر من «إجراءات مضادة» بسبب قيود الرقائق الأمريكية',
 'بكين قالت إن قانونًا أمريكيًا مقترحًا لتنظيم تصدير رقائق الذكاء الاصطناعي «سيعطّل سلاسل الإمداد العالمية»، وإنها سترد إذا سار عليه العمل.',
 ['حذّرت الصين الاثنين من «إجراءات مضادة حازمة» إذا طبّقت الولايات المتحدة قيودًا مقترحة على تصدير رقائق الذكاء الاصطناعي، بحسب الجزيرة.',
  'وقالت المتحدثة باسم وزارة الخارجية ماو نينغ إن التشريع المقترح «سيعطّل سلاسل الإمداد العالمية للرقائق ويقوّض التعاون الدولي في الذكاء الاصطناعي».',
  '## قانون في الكونغرس',
  'وكان مجلس النواب الأمريكي أقرّ الأحد قانونًا لضبط صادرات الرقائق المتقدمة ومعدات تصنيعها، وينتظر توقيع الرئيس، وسط مخاوف من تأثيره على شركات التكنولوجيا الأمريكية نفسها.',
  'ويأتي ذلك في وقت يقود فيه ترامب حملة صارمة ضد واردات الرقائق، ويستهدف الرئيس المنتخب تعزيز الإنتاج المحلي الأمريكي.'],
 'assets/img/chiwan-port.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/28/china-warns-of-countermeasures-over-proposed-us-ai-chip-restrictions',
 tags=['الصين','رقائق','اقتصاد']))
new.append(art('world-yemen-taiz-lahij-advance-dec28','world',
 'قوات الحكومة اليمنية تعلن تقدمًا في تعز ولحج.. والحوثيون يهاجمون جدة',
 'الحكومة المعترف بها قالت إنها نفذت ضربات جوية على مواقع الحوثيين في تعز ولحج ومأرب، فيما أعلنت السعودية اعتراض ثلاث مسيّرات فوق أراضيها.',
 ['أعلنت قوات الحكومة اليمنية المعترف بها دوليًا تقدمًا في محافظتي تعز ولحج جنوب غربي البلاد، مع استمرار المواجهات على عدة جبهات، بحسب الجزيرة.',
  'وقالت الحكومة الاثنين إن قواتها نفذت ضربات جوية على مواقع الحوثيين في جبهات تعز ولحج ومأرب، وإنها سيطرت على مواقع ودمّرت مركبات للحوثيين.',
  '## ضحايا في تعز',
  'وأعلن مكتب شؤون الحصار في تعز مقتل مدنيين اثنين على الأقل وإصابة خمسة في قصف وصفتُه بـ«العشوائي» على المدينة وضواحيها، في وقت تدور فيه معارك في جبل صبر المطل على المدينة.',
  'وفي تطور منفصل، أعلنت السعودية اعتراض ثلاث مسيّرات أطلقها الحوثيون فوق المملكة الاثنين، بعدما أعلن الحوثيون مسؤوليتهم عن هجوم على محطة كهرباء في جدة.'],
 'assets/img/new-heli.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/28/yemeni-government-forces-advance-in-taiz-lahij-whats-the-latest',
 tags=['اليمن','الحوثيون','تعز']))
new.append(art('egypt-sawiris-retire-sportswear-idea-dec28','egypt',
 'ساويرس عن فكرة «براند» ملابس رياضية مصرية: «عايز أتقاعد»',
 'رد رجل الأعمال نجيب ساويرس على مقترح من أحد متابعيه بأنه يريد التقاعد أو العمل ساعات قليلة، وأنه لم يعد متحمسًا لمشاريع جديدة.',
 ['أبدى رجل الأعمال المصري نجيب ساويرس رغبته في التقاعد أو تقليص ساعات عمله، مؤكدًا أنه لم يعد متحمسًا لخوض مشاريع استثمارية جديدة الآن، بحسب CNN بالعربية.',
  'وجاء ذلك ردًا على مقترح من أحد متابعيه على منصة «إكس» بإطلاق علامة تجارية مصرية للملابس الرياضية تنافس العلامات العالمية، ويكون نادي «زد» راعيها الرسمي.',
  '## «مش عايز شغل جديد»',
  'وعلّق ساويرس على التدوينة قائلًا: «انا عايز اتقاعد او اشتغل كام ساعة بس مش عايز شغل جديد».',
  'ويمتلك ساويرس نادي «زد» منذ نوفمبر/تشرين الثاني 2020، ويحتل الفريق المركز الثامن في جدول ترتيب المرحلة الأولى من الدوري المصري برصيد 18 نقطة.'],
 'assets/img/cairo.jpg','CNN بالعربية',
 'https://arabic.cnn.com/sport/article/2026/12/28/naguib-sawiris-sportswear-brand',
 tags=['مصر','ساويرس','رياضة']))
new.append(art('sports-afcon-motsepe-inspection-dec28','sports',
 'موتسيبي يقود تفتيشًا على ملاعب كأس أفريقيا في كينيا وتنزانيا وأوغندا',
 'رئيس الاتحاد الأفريقي لكرة القدم سيزور الدول الثلاث نهاية يناير المقبل، قبل خمسة أشهر من انطلاق البطولة التي تعود إلى شرق أفريقيا لأول مرة منذ 1976.',
 ['يقود رئيس الاتحاد الأفريقي لكرة القدم باتريس موتسيبي تفتيشًا على منشآت كأس الأمم الأفريقية في كينيا وتنزانيا وأوغندا، مع استمرار المخاوف بشأن جاهزية الدول الثلاث لاستضافة البطولة في يونيو، بحسب الجزيرة.',
  'وقال موتسيبي في رسالة رأس السنة التي أصدرها الاتحاد الاثنين إن وفدًا سيبدأ زيارة للدول الثلاث نهاية يناير 2027 «لتشجيع ودعم أعمال بناء وتطوير المنشآت الكروية الجارية».',
  '## موعد البطولة',
  'وتقام البطولة بمشاركة 24 منتخبًا من 19 يونيو إلى 17 يوليو، في مدن أروشا ودار السلام وزنزبار بتنزانيا، وهويما وكمبالا بأوغندا، والعاصمة الكينية نيروبي حيث يُفتتح ملعب «تالانتا» بسعة 60 ألف متفرج في 5 يناير بمباراة بين أياكس وبايرن ميونخ.',
  'وتعود كأس الأمم إلى شرق أفريقيا لأول مرة منذ 1976 عندما استضافتها إثيوبيا.'],
 'assets/img/stadium.jpg','الجزيرة',
 'https://www.aljazeera.com/sports/2026/12/28/caf-president-motsepe-to-lead-afcon-inspection-amid-readiness-concerns',
 tags=['أفريقيا','كأس الأمم','رياضة']))
new.append(art('sports-sydney-hobart-tribeca-loyal-dec28','sports',
 '«تريبيكا لويال» تحصد خط الشرف في سباق سيدني-هوبارت',
 'المركب الأسترالي بقيادة أنتوني بيل قطع السباق في يومين وخمس ساعات و46 دقيقة، في واحدة من أصعب نسخ السباق بسبب الرياح الضعيفة في اليوم الأول.',
 ['فاز المركب الأسترالي «تريبيكا لويال» بخط الشرف في سباق سيدني-هوبارت لليخوت، بعدما قطع المسافة حتى هوبارت في يومين وخمس ساعات و46 دقيقة و28 ثانية، بحسب الجزيرة.',
  'وكان المركب، المعروف سابقًا باسم «ماستر لوك كومانش»، المرشح الأبرز قبل السباق، وأكمل فوزه الثاني على التوالي بعد نسخة 2025.',
  '## طاقم من النجوم',
  'وضم الطاقم البحّار الأسترالي توم سلينجسبي الحاصل على ذهبية أولمبية وثلاثة ألقاب في كأس أمريكا، فيما أصبح القبطان أنتوني بيل فائزًا بالسباق للمرة الثالثة.',
  'وعانى السباق من رياح ضعيفة جدًا في يومه الأول أبعدت أي محاولة لتحطيم الرقم القياسي المسجل باسم «كومانش» في 2017، قبل أن تشتد الرياح ليلًا وتتيح للمركب التقدم.'],
 'assets/img/chiwan-port.jpg','الجزيرة',
 'https://www.aljazeera.com/sports/2026/12/28/tribeca-loyal-wins-line-honours-in-the-sydney-hobart-yacht-race-in-australia',
 tags=['سباقات','أستراليا','رياضة']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-us-strike-cuba-havana-dec28':
        a['date']=DATE
        a['body']=a['body']+['## «الضربة استُكملت بنجاح»',
          'وأعلن الرئيس الأمريكي دونالد ترامب مساء الاثنين أن الضربات «استُكملت بنجاح وكانت مثالية»، وقال إن الجيش الأمريكي استخدم أحدث قدراته الاستخباراتية والعسكرية، واتهم نظام هافانا بالتجسس على الولايات المتحدة، بحسب بي بي سي عربي.',
          'وفي تطور لاحق، أعلنت كوبا قطع علاقاتها الدبلوماسية مع الولايات المتحدة وتعهدت بالرد «بقوة»، بحسب الجزيرة، في تصعيد هو الأول من نوعه بين البلدين منذ عقود.']
    if a['id']=='world-lebanon-bekaa-strikes-dec27':
        a['date']=DATE
        a['body']=a['body']+['## الجيش: الانفجارات بسبب حريق',
          'وفي بيروت، أعلن الجيش اللبناني مساء الاثنين أن الانفجارات التي دوّت في الضاحية الجنوبية ليلًا نتجت عن نشوب حريق في أحد الأبنية وفق المعطيات الأولية، من دون ذكر تفاصيل أخرى، بحسب بي بي سي عربي.',
          'وكان الجيش الإسرائيلي أكد فجر الاثنين عدم شنّ أي غارات على الضاحية، ما ترك تساؤلات حول مصدر الانفجارات قبل توضيح الجيش اللبناني.']
    if a['id']=='world-california-sikh-temple-shooting-dec28': a['featured']=False
for a in d['articles']:
    if a['id']!='world-iran-us-letter-direct-talks-dec28': a['featured']=False

d['breaking_ticker']=['كوبا تقطع علاقاتها الدبلوماسية مع أمريكا وتتوعد بالرد','ترامب: الضربات على كوبا «استُكملت بنجاح»','إيران تؤكد تلقيها رسالة أمريكية للمحادثات المباشرة','إطلاق نار في معبد سيخي بكاليفورنيا: 6 مصابين']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks28e.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'28 ديسمبر 2026 | آخر مراجعة 5:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري.','data_date':'28 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.8320,'sell':53.9320},
   {'code':'EUR','name':'اليورو','buy':57.4334,'sell':57.7666},
   {'code':'SAR','name':'الريال السعودي','buy':14.3437,'sell':14.3742},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.6557,'sell':14.6858},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':68.6466,'sell':69.0114}],
 'gold_rates':[{'label':'عيار 24','price':6394},{'label':'عيار 21','price':5595},{'label':'عيار 18','price':4796},{'label':'الجنيه الذهب','price':44760}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك.',
   'updated_date':'28/12/2026','updated_time':'17:00',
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
