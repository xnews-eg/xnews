# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-28T21:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-cuba-diaz-canel-no-attack-dec28','world',
 'دياز كانيل: كوبا «لن تهاجم أمريكا أبدًا».. وترامب يهدد بالمضي «حتى النهاية»',
 'الرئيس الكوبي أكد أن بلاده لن تهاجم الولايات المتحدة، بعد تهديد ترامب بهجوم «مدمر وساحق» إذا ردت هافانا، في وقت قطعت فيه كوبا العلاقات الدبلوماسية مع واشنطن.',
 ['أكد الرئيس الكوبي ميغيل دياز كانيل، الاثنين، أن بلاده «لن تهاجم الولايات المتحدة أبدًا»، في ظل تصاعد التوتر مع واشنطن بعد الضربات الأمريكية على منشآت في هافانا، بحسب بي بي سي عربي.',
  'وكان الرئيس الأمريكي دونالد ترامب لوّح بمزيد من الضربات، قائلًا إن الولايات المتحدة قد تمضي «حتى النهاية» في عملياتها العسكرية ضد الجزيرة، ووصف النظام الكوبي بأنه «نظام شيوعي مستبد» اتهمه بممارسة «الإرهاب» لعقود وبتحويل البلاد إلى «معسكرات للتعذيب والقتل».',
  '## إمهال الدبلوماسيين',
  'وفي وقت سابق الاثنين، أعلنت كوبا قطع علاقاتها الدبلوماسية مع الولايات المتحدة على خلفية الضربات، وأمهلت الدبلوماسيين الأمريكيين موعدًا للمغادرة، بحسب CNN بالعربية.',
  'وقال وزير خارجية كوبا إن قادة البلاد «سيتقاتلون ويموتون هنا إن لزم الأمر»، في إشارة إلى راؤول كاسترو ودياز كانيل، فيما هدد ترامب بأن الرد الكوبي سيقابل بهجوم «مدمر وساحق».'],
 'assets/img/new-havana.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/c9p882d3d7rko',
 featured=True,breaking=True,tags=['كوبا','أمريكا','ترامب']))
new.append(art('world-russia-strikes-ukraine-finland-missile-dec28','world',
 'ضربات روسية تقتل 8 في أوكرانيا.. وبوتين يبلغ فنلندا أن صاروخًا عبر حدودها',
 'السلطات الأوكرانية قالت إن أربعة قتلوا في خاركيف وحدها، فيما أبلغ الرئيس الروسي نظيره الفنلندي أن صاروخ كروز دخل الأجواء الفنلندية الأسبوع الماضي في «حادث غير متعمد».',
 ['قتل ثمانية أشخاص على الأقل في ضربات روسية على أوكرانيا، بينهم أربعة في منطقة خاركيف شرقي البلاد، بحسب السلطات الإقليمية نقلًا عن الجزيرة.',
  'وقالت النيابة في خاركيف إن الضربات استهدفت مبانٍ سكنية ومنشآت مدنية، فيما أعلنت السلطات في كييف إصابة عدد آخر وتضرر مبانٍ إدارية بضربات مسيّرات.',
  '## صاروخ في فنلندا',
  'وفي تطور منفصل، أبلغ الرئيس الروسي فلاديمير بوتين نظيره الفنلندي ألكسندر ستوب أن صاروخ كروز روسيًا دخل الأجواء الفنلندية الأسبوع الماضي، ووصف الحادث بأنه «غير متعمد»، بحسب الجزيرة.',
  'ويأتي ذلك في وقت تتصاعد فيه الضربات الروسية على البنية التحتية الأوكرانية، مع اقتراب العام الجديد ووسط مساعٍ أمريكية لوقف الحرب.'],
 'assets/img/new-heli.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/28/russian-strikes-kill-8-in-ukraine-as-putin-confirms-missile-entered-finland',
 tags=['أوكرانيا','روسيا','حرب']))
new.append(art('economy-airlines-halt-cuba-flights-dec28','economy',
 'شركات طيران كبرى توقف رحلاتها إلى كوبا.. وتحويل مسارات بعيدًا عن أجوائها',
 'بعد الضربات الأمريكية على هافانا، علّقت شركات رحلاتها إلى العاصمة الكوبية حتى الثلاثاء على الأقل، ومددت واشنطن والاتحاد الأوروبي قيود الأجواء.',
 ['علّقت شركات طيران كبرى رحلاتها إلى العاصمة الكوبية هافانا بعد الضربات الأمريكية على حوض بناء سفن ومنشأة عسكرية، فيما سارعت شركات أخرى إلى تحويل مساراتها لتجنب الأجواء الكوبية، بحسب الجزيرة.',
  'ومدّدت وكالة سلامة الطيران التابعة للاتحاد الأوروبي (EASA) وإدارة الطيران الفيدرالية الأمريكية (FAA) قيود الأجواء، ما يعني أن الرحلات إلى كوبا ستظل معلّقة حتى الثلاثاء على الأقل.',
  '## أثر على السياحة',
  'وتأتي الخطوة في وقت تعتمد فيه كوبا على السياحة كمصدر رئيسي للعملة الصعبة، بعد أشهر من أزمة وقود دفعتها إلى التحذير من عدم توفر وقود الطائرات في الجزيرة.',
  'ولم تعلن الشركات حتى الآن موعدًا لاستئناف الرحلات، في وقت تتزايد فيه التحذيرات من مزيد من التصعيد العسكري.'],
 'assets/img/airport-board.jpg','الجزيرة',
 'https://www.aljazeera.com/economy/2026/12/28/major-airlines-halt-flights-to-cuba-after-us-air-strikes',
 tags=['كوبا','طيران','اقتصاد']))
new.append(art('egypt-two-pound-coin-march-2027-dec28','egypt',
 'مصر تطرح عملة معدنية جديدة فئة 2 جنيه بنهاية مارس 2027',
 'مستشار وزير المالية للشؤون الهندسية قال إن الطرح سيبدأ بكمية 300 ألف قطعة يوميًا، وإن الكميات قابلة للزيادة حسب الطلب في السوق.',
 ['تستعد مصر لإصدار عملة معدنية جديدة فئة 2 جنيه، تُطرح في الأسواق بنهاية مارس/آذار 2027 بكمية مبدئية 300 ألف قطعة يوميًا، بحسب مستشار وزير المالية للشؤون الهندسية شريف حازم لـCNN بالعربية.',
  'وقال حازم إن الإصدار الجديد يهدف إلى تيسير المعاملات النقدية وتلبية احتياجات التداول في الأسواق، مع إمكانية زيادة الكميات المطروحة وفقًا لمعدلات الطلب.',
  '## لماذا عملة معدنية؟',
  'وتعتمد الأسواق المصرية على العملات المعدنية في معاملات يومية كثيرة، خاصة وسائل النقل والمرافق، إلى جانب استمرار تداول فئات الجنيه والنصف جنيه والربع جنيه.',
  'وأوضح حازم أن تحديد الكميات اليومية لا يرتبط بمحدودية الطاقة الإنتاجية لمصلحة الخزانة العامة وسك العملة، إذ تمتلك المصلحة قدرة على إنتاج كميات أكبر.'],
 'assets/img/dollars.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2026/12/28/egypt-to-issue-a-new-coin-by-the-end-of-march-2027',
 tags=['مصر','عملة','اقتصاد']))
new.append(art('world-iraq-escalation-hezbollah-brigades-dec28','world',
 'العراق يرفع درجة الإنذار.. تصعيد بين الحكومة وكتائب حزب الله',
 'بعد اعتقالات طالت قيادات في الكتائب، هددت الأخيرة باستهداف السفارة الأمريكية في بغداد ومصالح مرتبطة برئيس الوزراء، وانتشرت قوات أمنية بكثافة في العاصمة.',
 ['أعلن مكتب القائد العام للقوات المسلحة العراقية رفع درجة الإنذار ومستوى الاستعداد القتالي إلى أقصى مستوياتهما في عموم البلاد، بعد تهديدات أطلقتها كتائب حزب الله باستهداف السفارة الأمريكية في بغداد ومصالح اقتصادية مرتبطة برئيس الوزراء علي الزيدي، بحسب بي بي سي عربي.',
  'وجاءت التهديدات على خلفية حملة اعتقالات نفذتها الأجهزة الأمنية طالت عددًا من قيادات الكتائب وعناصرها.',
  '## تحذيرات للمودعين',
  'ودعا أبو مجاهد العساف، مسؤول أمني في الكتائب، السكان المقيمين قرب السفارة الأمريكية إلى الابتعاد عنها، وحث المودعين في مصرف مرتبط برئيس الوزراء على سحب ودائعهم، محذرًا من عواقب عدم الاستجابة.',
  'وشهدت بغداد انتشارًا أمنيًا مكثفًا، في وقت يبحث فيه الوسط السياسي عن صيغة لاحتواء التصعيد قبل أن يتوسع.'],
 'assets/img/stock.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/c6rmm7vn7elko',
 tags=['العراق','بغداد','تصعيد']))
new.append(art('sports-ronaldo-globe-soccer-stop-wars-dec28','sports',
 'رونالدو يبكي ويطالب قادة العالم: «أوقفوا الحروب» في حفل غلوب سوكر',
 'نجم النصر السعودي فاز بجائزة «الأعظم» في حفل دبي، ووجّه من المنصة رسالة طالب فيها بإنهاء الحروب، وسط تصفيق الحضور.',
 ['فاز النجم البرتغالي كريستيانو رونالدو بجائزة «الأعظم» في حفل جوائز غلوب سوكر بفندق أتلانتس النخلة في دبي، الاثنين، بحسب CNN بالعربية.',
  'وبدا رونالدو، لاعب النصر السعودي البالغ 41 عامًا، متأثرًا لحظة تسلّمه الجائزة، وذرف الدموع أمام الحضور.',
  '## «العالم يحتاج للسلام»',
  'وقال رونالدو من المنصة: «أريد أن أقول شيئًا، وهو الأهم: من فضلكم، الكبار في العالم، القادة الكبار، أوقفوا الحروب. العالم يحتاج للسلام في كل مكان، في كل بلد، وأي بلد أذهب إليها»، وفق CNN.',
  'وأضاف أن «القادة الكبار لا بد أن يجتمعوا ويقرروا» إنهاء الصراعات، في وقت تتزامن فيه الرسالة مع الضربات الأمريكية على كوبا والحرب في أوكرانيا.'],
 'assets/img/stadium2.jpg','CNN بالعربية',
 'https://arabic.cnn.com/sport/article/2026/12/28/ronaldo-calls-for-an-end-to-wars',
 tags=['رونالدو','غلوب سوكر','رياضة']))
new.append(art('odd-istanbul-building-collapse-highway-dec28','odd',
 'انهيار مبنى من 11 طابقًا على طريق في إسطنبول أثناء هدمه',
 'مشاهد أظهرت سقوط المبنى على الطريق أثناء عملية هدم ضمن مشروع تجديد حضري، والسلطات التركية تقول إنه لم يُقتل أو يُصب أحد.',
 ['انهار مبنى من 11 طابقًا على طريق سريع في إسطنبول أثناء عملية هدم، في مشاهد وثّقتها كاميرات المراقبة، بحسب الجزيرة.',
  'وقالت السلطات التركية إن الحادث وقع أثناء هدم «مُدار» ضمن مشروع تجديد حضري، وإنه لم يُقتل أو يُصب أحد.',
  '## هدم وإعادة بناء',
  'وتنفذ إسطنبول منذ سنوات مشروعات واسعة لإعادة بناء مبانٍ قديمة في أحياء مكتظة، وهي عمليات تتكرر فيها حوادث سقوط جزئي أو كلي لمبانٍ قيد الهدم.'],
 'assets/img/new-istanbul.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/28/building-in-istanbul-collapses-onto-highway-during-demolition',
 tags=['تركيا','إسطنبول','طرايف']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-us-strike-cuba-havana-dec28':
        a['date']=DATE
        a['body']=a['body']+['## تهديد بـ«هجوم مدمر»',
          'ومساء الاثنين، هدد ترامب كوبا بهجوم «مدمر وساحق» إذا ردت على الضربات الأمريكية، وقال في منشور على «تروث سوشيال» إن بلاده «ستمضي حتى النهاية» إذا لزم الأمر، بحسب CNN بالعربية.',
          'وأعلنت شركات طيران كبرى تعليق رحلاتها إلى هافانا حتى الثلاثاء على الأقل بعد قيود أجواء أمريكية وأوروبية.']
    if a['id']=='economy-china-ai-chip-countermeasures-dec28':
        a['date']=DATE
        a['body']=a['body']+['## ترامب يتراجع',
          'وفي تطور لاحق الاثنين، قال ترامب إنه لن يوقع مشروع القانون الذي يفرض قيودًا أشد على صادرات رقائق الذكاء الاصطناعي، ووصفه بأنه «غير ضروري» وقد يلحق «ضررًا بالغًا» بالعلاقات الأمريكية الصينية، على أن يسمح له بالمضي دون توقيعه، بحسب بي بي سي عربي.',
          'ويُعد ذلك تراجعًا عن موقفه في وقت سابق من الأسبوع حين قال إنه سيوقع التشريع الذي أقره الكونغرس بالإجماع، ويضم خمسة مشروعات قوانين تهدف إلى تقييد بيع معدات تصنيع الرقائق.']
    if a['id']=='world-ukraine-long-range-strike-dec27':
        a['date']=DATE
        a['body']=a['body']+['## ضربات جديدة',
          'وقُتل ثمانية أشخاص على الأقل في ضربات روسية على أوكرانيا الاثنين، بينهم أربعة في منطقة خاركيف، بحسب السلطات الإقليمية نقلًا عن الجزيرة.',
          'وأبلغ بوتين نظيره الفنلندي أن صاروخ كروز روسيًا دخل الأجواء الفنلندية الأسبوع الماضي في حادث «غير متعمد»، في مؤشر على اتساع أثر الحرب على دول الجوار.']
for a in d['articles']:
    if a['id']!='world-cuba-diaz-canel-no-attack-dec28': a['featured']=False

d['breaking_ticker']=['دياز كانيل: كوبا «لن تهاجم أمريكا أبدًا»','ترامب يهدد كوبا بهجوم «مدمر وساحق»','8 قتلى في ضربات روسية على أوكرانيا','شركات طيران توقف رحلاتها إلى هافانا']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks28n.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'28 ديسمبر 2026 | آخر مراجعة 9:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري.','data_date':'28 ديسمبر 2026'},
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
   'updated_date':'28/12/2026','updated_time':'20:39',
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
