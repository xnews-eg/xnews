# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-30T13:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-trump-cuba-good-talks-conditions-dec30','world',
 'ترامب يشيد بـ«محادثات جيدة للغاية» مع كوبيين.. ويقول إن واشنطن عرضت شروطها على هافانا',
 'الرئيس الأمريكي قال إن روبيو أجرى محادثات مع شخصيات كوبية لم يسمها، وإن واشنطن عرضت شروطها، فيما حضّ المجتمع الدولي على منع أي عمل عسكري جديد.',
 ['أشاد الرئيس الأمريكي دونالد ترامب، الثلاثاء، بـ«محادثات جيدة للغاية» مع شخصيات في كوبا، في أعقاب الضربات الأمريكية على الجزيرة، بحسب بي بي سي عربي.',
  'وقال ترامب خلال مأدبة عشاء في مارالاغو ضمت قادة من أمريكا اللاتينية ينتمون إلى تحالف «درع الأمريكتين» الذي تقوده واشنطن، إن وزير الخارجية ماركو روبيو أجرى «محادثات جيدة للغاية» مع شخصيات كوبية لم يسمّها، وإن روبيو عرض «شروط» الولايات المتحدة على السلطات الكوبية.',
  '## هافانا تنفي',
  'لكن كوبا نفت إجراء أي محادثات مع واشنطن، مؤكدة أنها «لا تتفاوض تحت الضغط»، وذلك بعد يوم من قطع العلاقات الدبلوماسية بين البلدين.',
  'وفي المقابل، حضّ المجتمع الدولي واشنطن على الامتناع عن شن أي عمل عسكري جديد، بعد إدانة الأمين العام للأمم المتحدة للضربة في جلسة مجلس الأمن.'],
 'assets/img/new-havana.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/ck244105v523o',
 featured=True,breaking=True,tags=['كوبا','أمريكا','ترامب']))
new.append(art('world-iran-warns-south-korea-hormuz-dec30','world',
 'إيران تحذر كوريا الجنوبية من «عواقب» بسبب عمليات بحرية قرب هرمز',
 'طهران قالت إن توسيع سيول لنطاق عملياتها البحرية إلى مياه أقرب لسواحلها سيكون له تبعات، في وقت تتصاعد فيه التوترات حول المضيق.',
 ['حذرت إيران كوريا الجنوبية من «عواقب» بسبب توسيع عملياتها البحرية إلى مناطق أقرب من السواحل الإيرانية قرب مضيق هرمز، بحسب الجزيرة.',
  'ويأتي التحذير في وقت يشهد فيه المضيق توترًا متصاعدًا بعد سلسلة حوادث استهدفت ناقلات غاز قطرية، آخرها إصابة الناقلة «بو سمرة» بأجسام مجهولة.',
  '## حساسية المضيق',
  'ويمر عبر مضيق هرمز نحو خمس إمدادات النفط العالمية، ما يجعل أي تصعيد فيه ملفًا حساسًا للأسواق وللتحالفات العسكرية في المنطقة.'],
 'assets/img/hormuz.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/why-iran-has-warned-south-korea-over-naval-operations-near-hormuz',
 tags=['إيران','هرمز','كوريا الجنوبية']))
new.append(art('world-mongolia-11-year-old-buddhist-leader-dec30','world',
 'منغوليا تنصّب صبيًا عمره 11 عامًا أعلى سلطة بوذية في البلاد',
 'المراسم أثارت انتقاد الصين التي تعتبر لها سلطة على اختيار القيادات البوذية، بعد ثلاث سنوات من تعرّف الدالاي لاما عليه.',
 ['نُصّب صبي عمره 11 عامًا أعلى قيادة بوذية في منغوليا، بعد ثلاث سنوات من إعلان الدالاي لاما أنه التجسيد الجديد لشخصية دينية بارزة، بحسب الجزيرة.',
  'وأثارت المراسم انتقاد الصين التي تؤكد أن لها سلطة على اختيار القيادات البوذية، وهو خلاف قديم بين بكين ودالاي لاما المنفي.',
  '## رمزية سياسية',
  'ويحمل المنصب رمزية دينية وسياسية في منغوليا، حيث تعتبر السلطات الصينية أي اعتراف خارجي بقيادة بوذية تهديدًا لنفوذها.'],
 'assets/img/azhar.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/30/mongolia-names-11-year-old-boy-as-its-highest-buddhist-leader',
 tags=['منغوليا','بوذية','الصين']))
new.append(art('world-turkiye-s400-leave-country-dec30','world',
 'تركيا: منظومات S-400 الروسية خرجت من البلاد',
 'أنقرة تنقل ملكية منظومات الدفاع الروسية في إطار مسعاها لشراء مقاتلات F-35 الأمريكية، في تحول كبير في سياستها الدفاعية.',
 ['أعلنت تركيا أن منظومات S-400 الروسية للدفاع الجوي خرجت من البلاد، في إطار نقل ملكيتها ضمن مسعى أنقرة لشراء مقاتلات F-35 الأمريكية، بحسب الجزيرة.',
  'وكانت صفقة S-400 قد أثارت أزمة كبرى مع واشنطن وأدت إلى استبعاد تركيا من برنامج F-35 عام 2019، قبل أن تبدأ العلاقات في التحسن خلال السنوات الأخيرة.',
  '## عودة محتملة للبرنامج',
  'ويرى مراقبون أن التخلي عن المنظومات قد يمهد لعودة تركيا إلى برنامج المقاتلات الأمريكي، في وقت تعيد فيه أنقرة ترتيب تحالفاتها الدفاعية.'],
 'assets/img/pentagon.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/turkiye-says-russian-made-s-400-missile-systems-leave-the-country',
 tags=['تركيا','دفاع','أمريكا']))
new.append(art('world-israel-427-settlement-homes-dec30','world',
 'إسرائيل تدرس 427 وحدة استيطانية جديدة في الضفة الغربية',
 'حركة «السلام الآن» قالت إن الخطط ستشرّع بؤرة استيطانية قرب بيت ساحور وتضيف نحو 400 وحدة في مستوطنة بروخين.',
 ['تدرس إسرائيل خططًا لإقرار 427 وحدة استيطانية جديدة في الضفة الغربية المحتلة، بحسب حركة «السلام الآن» نقلًا عن الجزيرة.',
  'وقالت الحركة إن الخطط ستشرّع بؤرة استيطانية قرب بيت ساحور، وتضيف نحو 400 وحدة في مستوطنة بروخين.',
  '## إدانة دولية',
  'وتعتبر الأمم المتحدة والاتحاد الأوروبي المستوطنات في الضفة الغربية مخالفة للقانون الدولي، فيما تتزايد وتيرة الإقرارات الاستيطانية في الأشهر الأخيرة.'],
 'assets/img/parliament.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/israel-considers-427-new-settlement-homes-in-occupied-west-bank',
 tags=['إسرائيل','استيطان','فلسطين']))
new.append(art('trend-dune-china-dalai-lama-row-dec30','trend',
 '«ديون» تُعرض في الصين بعد إلغاء العرض الأول بسبب الدالاي لاما',
 'العرض الأول للجزء الثالث أُلغي بعد تصريح مصمم الأزياء بأن رداءً في الفيلم استُلهم من الدالاي لاما، قبل أن تعود الصالات لعرضه.',
 ['عاد فيلم «ديون: الجزء الثالث» إلى صالات السينما في الصين بعد إلغاء عرضه الأول بسبب أزمة تتعلق بالدالاي لاما، بحسب الجزيرة.',
  'وكان العرض الأول قد أُلغي بعد أن قال مصمم أزياء الفيلم إن رداءً استُخدم في العمل استُلهم من ملابس الدالاي لاما، ما أثار غضب السلطات الصينية.',
  '## سوق حساس',
  'وتُعد الصين سوقًا مهمة لإيرادات الأفلام العالمية، لكنها تخضع لرقابة صارمة تجعل أي إشارة لشخصيات أو رموز محظورة كافية لإيقاف عرض عمل كامل.'],
 'assets/img/stock.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/dune-to-show-in-china-after-premiere-cancelled-over-dalai-lama-row',
 tags=['سينما','الصين','ترند']))
new.append(art('world-london-police-phone-snatching-dec30','world',
 'مطاردات ليلية وشرطة بملابس مدنية.. وحدة لندن لمكافحة انتزاع الهواتف',
 'وحدة خاصة في شرطة لندن تلاحق عصابات تسرق الهواتف في الشارع، في وقت أصبحت فيه هذه الجريمة واحدة من أكثر الجرائم شيوعًا في العاصمة.',
 ['رافقت CNN وحدة خاصة في شرطة لندن مخصصة لملاحقة عصابات انتزاع الهواتف، في مطاردات ليلية وعمليات لعناصر بملابس مدنية، بحسب CNN بالعربية.',
  'وتقول الشرطة إن سرقة الهواتف أصبحت من أكثر الجرائم شيوعًا في العاصمة، وإن العصابات تستهدف المارة قرب محطات المترو والمناطق المزدحمة.',
  '## تقنية وتنظيم',
  'وتعتمد الوحدة على تحليل بيانات الأجهزة المسروقة وتتبع مسارات بيعها، في وقت تطالب فيه جهات رسمية شركات التكنولوجيا بتسهيل تعطيل الأجهزة المسروقة نهائيًا.'],
 'assets/img/phone.jpg','CNN بالعربية',
 'https://arabic.cnn.com/world/article/2026/12/30/london-police-phone-snatching',
 tags=['لندن','جرائم','شرطة']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='economy-jazan-refinery-vessel-hit-dec30':
        a['date']=DATE
        a['body']=a['body']+['## «التحالف» يرد',
          'وأعلن تحالف دعم الشرعية في اليمن بقيادة السعودية، الأربعاء، اعتراض وتدمير طائرتين مسيّرتين وصاروخين من نوع «كروز» أطلقها الحوثيون باتجاه السعودية، متوعدًا برد عسكري على مصادر التهديد، بحسب CNN بالعربية.']
    if a['id']=='economy-qatar-gas-carrier-hormuz-hit-dec29':
        a['date']=DATE
        a['body']=a['body']+['## إدانة قطرية جديدة',
          'وجدد مجلس الوزراء القطري، الأربعاء، إدانة بلاده بأشد العبارات لما وصفه بـ«الاعتداء الإيراني» على ناقلة الغاز «الشمال»، واصفًا إياه بـ«عمل عدائي وانتهاك صارخ للقانون الدولي»، ومؤكدًا احتفاظ الدوحة بحقها في اتخاذ التدابير لحماية أمنها.']
    if a['id']=='world-gaza-storm-floods-tents-toll-75k-dec29':
        a['date']=DATE
        a['body']=a['body']+['## يوم ثانٍ من الأمطار',
          'وحذرت الأمم المتحدة من أن الأمطار الغزيرة تفاقم الأزمة في غزة، مع غرق الخيام لليوم الثاني على التوالي، ومياه الصرف تزيد معاناة النازحين في المخيمات.']
    if a['id']=='world-bangladesh-alert-hasina-return-dec25':
        a['date']=DATE
        a['body']=a['body']+['## حملة أمنية',
          'وبعد فشل محاولة عودتها، أطلقت بنغلاديش حملة أمنية وصفتها السلطات بأنها تهدف إلى «القضاء على الإرهاب»، بعد اشتباكات عنيفة رافقت محاولة العودة، بحسب الجزيرة.']
for a in d['articles']:
    if a['id']!='world-trump-cuba-good-talks-conditions-dec30': a['featured']=False

d['breaking_ticker']=['ترامب: «محادثات جيدة للغاية» مع كوبيين وهافانا تنفي','«التحالف» يدمر مسيّرتين وصاروخي كروز حوثيين','قطر تجدد إدانة «الاعتداء الإيراني» على «الشمال»','إيران تحذر كوريا الجنوبية بشأن هرمز']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks30p.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'30 ديسمبر 2026 | آخر مراجعة 1:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'29 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.7494,'sell':53.8494},
   {'code':'EUR','name':'اليورو','buy':57.3077,'sell':57.5651},
   {'code':'SAR','name':'الريال السعودي','buy':14.3217,'sell':14.3579},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.6333,'sell':14.6625},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':68.6219,'sell':68.9758}],
 'gold_rates':[{'label':'عيار 24','price':6371},{'label':'عيار 21','price':5575},{'label':'عيار 18','price':4779},{'label':'الجنيه الذهب','price':44600}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك. في فرق واضح بين بنوك مصرية عند 53.83/53.93 وبنوك خليجية عند 53.40/53.50.',
   'updated_date':'30/12/2026','updated_time':'13:07',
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
