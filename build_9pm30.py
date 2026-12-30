# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-30T21:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-hezbollah-denies-arms-tripoli-bus-dec30','world',
 'حزب الله ينفي وجود أسلحة في حافلة طرابلس.. والجيش اللبناني: الكشف الأولي لم يُظهر ذخائر',
 'الحزب قال إن الحافلة مدنية، والجيش اللبناني أعلن أن الكشف الميداني الأولي لم يُظهر أسلحة أو ذخائر، وإنه أوقف سوريين اثنين فرا منها.',
 ['نفى حزب الله وجود أسلحة تابعة له داخل حافلة مدنية سورية استهدفتها مسيّرة إسرائيلية في طرابلس شمال لبنان، الأربعاء، بحسب بي بي سي عربي.',
  'وقال الجيش اللبناني في بيان إن الكشف الميداني الأولي لم يُظهر وجود أسلحة أو ذخائر حربية داخل الحافلة، وإن الاستهداف لم يسفر عن إصابات، وإنه أوقف شخصين سوريين فرا من الحافلة قبيل استهدافها.',
  '## رواية إسرائيلية',
  'وكان الجيش الإسرائيلي أعلن أنه استهدف «شحنة أسلحة» قال إنها كانت مخصصة لحزب الله في منطقة طرابلس، وإن محاولة نقلها جرت باستخدام مركبة مدنية.',
  'ويتصاعد التوتر في لبنان بعد الحادث، مع إغلاق أنصار حزب الله طرقًا رئيسية في بيروت احتجاجًا على الضربة.'],
 'assets/img/new-beqaa.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/cvx220g5zzkeo',
 featured=True,breaking=True,tags=['لبنان','حزب الله','إسرائيل']))
new.append(art('world-uae-mediation-700-prisoners-russia-ukraine-dec30','world',
 'الإمارات تعلن وساطة مع أمريكا لتبادل 700 أسير بين روسيا وأوكرانيا',
 'الوساطة شملت 350 أسيرًا من كل جانب، ليرتفع إجمالي من جرى تبادلهم عبر الوساطات الإماراتية إلى 11,241 أسيرًا.',
 ['أعلنت الإمارات، الأربعاء، نجاح جهود وساطة مشتركة جديدة مع الولايات المتحدة بين روسيا وأوكرانيا، أسفرت عن تبادل شمل 350 أسيرًا من كل جانب، بإجمالي 700 أسير، بحسب وكالة أنباء الإمارات «وام» نقلًا عن CNN بالعربية.',
  'وبذلك يرتفع إجمالي عدد الأسرى الذين جرى تبادلهم بين روسيا وأوكرانيا عبر هذه الوساطات إلى 11,241 أسيرًا.',
  '## شكر للطرفين',
  'وأعربت وزارة الخارجية الإماراتية عن شكرها لروسيا وأوكرانيا على تعاونهما مع جهود الوساطة، في وقت تتواصل فيه المعارك على الجبهات رغم حديث عن هدنة مرتقبة حول رأس السنة.'],
 'assets/img/airport-board.jpg','CNN بالعربية',
 'https://arabic.cnn.com/world/article/2026/12/30/uae-successful-mediation-us-exchange-700-prisoners-russia-ukraine',
 tags=['الإمارات','روسيا','أوكرانيا']))
new.append(art('world-switzerland-offers-mediate-cuba-crisis-dec30','world',
 'سويسرا تعرض التوسط في أزمة كوبا مع تصاعد الانتقادات الأوروبية',
 'برن عرضت لعب دور الوسيط بين واشنطن وهافانا، مستندة إلى تاريخ طويل في تمثيل المصالح الأمريكية في كوبا، فيما تتزايد الانتقادات الأوروبية للضربات.',
 ['عرضت سويسرا التوسط في الأزمة بين الولايات المتحدة وكوبا، في وقت تتصاعد فيه الانتقادات الأوروبية للضربات الأمريكية، بحسب الجزيرة.',
  'ولسويسرا تاريخ طويل في العمل كوسيط دبلوماسي بين واشنطن وهافانا بموجب تفويض، إذ تمثل المصالح الأمريكية في الجزيرة منذ عقود.',
  '## انتقادات أوروبية',
  'وانضمت ألمانيا إلى فرنسا وبريطانيا في التشكيك في شرعية الضربات، فيما يتواصل الجدل حول الأساس القانوني للعملية وتداعياتها على النظام الدولي.'],
 'assets/img/stock.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/switzerland-offers-to-negotiate-us-cuba-crisis-as-european-criticism-grows',
 tags=['كوبا','سويسرا','دبلوماسية']))
new.append(art('world-netanyahu-denies-israel-intel-cuba-drones-dec30','world',
 'نتنياهو ينفي علمه بمشاركة استخبارات إسرائيلية عن مسيّرات إيران في كوبا',
 'تقرير قال إن إسرائيل شاركت مع ترامب في يونيو 2025 معلومات تفيد بأن إيران زوّدت كوبا بمسيّرات، وهو ما نفى رئيس الوزراء الإسرائيلي معرفته به.',
 ['نفى رئيس الوزراء الإسرائيلي بنيامين نتنياهو علمه بتقرير يفيد بأن إسرائيل شاركت مع الرئيس الأمريكي دونالد ترامب معلومات استخبارية عن مسيّرات إيرانية في كوبا، بحسب الجزيرة.',
  'وقال التقرير إن إسرائيل أبلغت واشنطن في يونيو/حزيران 2025 أن إيران زوّدت كوبا بمسيّرات، وهو ما استندت إليه واشنطن لاحقًا في تبرير الضربات.',
  '## جدل حول المبررات',
  'ويأتي النفي في وقت تتزايد فيه الشكوك حول الأدلة التي قدمتها إدارة ترامب لتبرير العملية، مع تشكيك مسؤولين سابقين وخبراء في وجود «تهديد وشيك».'],
 'assets/img/parliament.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/netanyahu-denies-knowledge-of-israel-intel-sharing-on-iran-drones-in-cuba',
 tags=['إسرائيل','كوبا','استخبارات']))
new.append(art('world-russia-strikes-kyiv-kindergarten-dec30','world',
 'ضربات روسية على كييف تضرر روضة أطفال.. قبل هدنة مرتقبة لرأس السنة',
 'الضربات أضرت بثلاثة مبانٍ سكنية على الأقل وروضة أطفال في كييف، وأدت إلى انقطاع المياه، في وقت تتحدث فيه تقارير عن هدنة محتملة.',
 ['أضرت ضربات روسية بثلاثة مبانٍ سكنية على الأقل وروضة أطفال في كييف، بينما أدت هجمات صاروخية وبمسيّرات إلى انقطاع المياه، بحسب الجزيرة.',
  'وتأتي الضربات قبل حديث عن هدنة محتملة حول رأس السنة، في وقت تتواصل فيه المعارك على جبهات عدة.',
  '## تبادل أسرى',
  'وفي السياق نفسه، أعلنت الإمارات نجاح وساطة مشتركة مع الولايات المتحدة لتبادل 700 أسير بين روسيا وأوكرانيا، في مؤشر على استمرار القنوات الدبلوماسية رغم القتال.'],
 'assets/img/new-heli.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/30/30-12-clip-russia-strikes-kyiv-kindergarten-ceasefire',
 tags=['أوكرانيا','روسيا','حرب']))
new.append(art('economy-snap-500m-teen-safety-dec30','economy',
 'سناب تدفع حتى 500 مليون دولار لتسوية قضية سلامة المراهقين',
 'الشركة الأم لسنابشات وافقت على التسوية وأدخلت ضمانات جديدة تحد من استخدام المنصة للمراهقين.',
 ['وافقت شركة سناب، المالكة لتطبيق سنابشات، على دفع ما يصل إلى 500 مليون دولار في تسوية تتعلق بسلامة المراهقين وحدود الاستخدام، بحسب الجزيرة.',
  'وتشمل التسوية تغييرات في طريقة عمل المنصة للمستخدمين الصغار، من بينها ضمانات إضافية للحد من الاستخدام المفرط.',
  '## ضغوط تنظيمية',
  'وتأتي التسوية في وقت تتزايد فيه الضغوط على منصات التواصل في الولايات المتحدة وأوروبا بشأن أثرها على صحة المراهقين النفسية.'],
 'assets/img/phone.jpg','الجزيرة',
 'https://www.aljazeera.com/economy/2026/12/30/snap-agrees-to-pay-up-to-500m-over-teen-safety-and-usage-limits',
 tags=['سناب','تقنية','تنظيم']))
new.append(art('economy-south-korea-blocks-naver-crypto-deal-dec30','economy',
 'كوريا الجنوبية تمنع «نيفر» من شراء منصة عملات مشفرة بـ11 مليار دولار',
 'الجهة التنظيمية قالت إن الصفقة كانت ستمنح نيفر سيطرة على إصدار وتوزيع ومدفوعات العملات المستقرة.',
 ['منعت الجهة التنظيمية في كوريا الجنوبية شركة «نيفر» من إتمام صفقة بقيمة 11 مليار دولار لشراء منصة عملات مشفرة، بحسب الجزيرة.',
  'وقالت الجهة إن الصفقة كانت ستمنح نيفر سيطرة على إصدار العملات المستقرة وتوزيعها ومدفوعاتها، ما يثير مخاوف تنظيمية.',
  '## سوق مستقرة',
  'ويأتي القرار في وقت تشدد فيه سيول الرقابة على سوق العملات المشفرة، بعد حوادث اختراق كبيرة وخسائر للمستثمرين الأفراد.'],
 'assets/img/dollars.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/south-korean-regulator-blocks-navers-11b-purchase-of-crypto-exchange',
 tags=['كوريا الجنوبية','عملات مشفرة','اقتصاد']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-israel-drone-strike-bus-tripoli-dec30':
        a['date']=DATE
        a['body']=a['body']+['## نفي حزب الله والكشف اللبناني',
          'ونفى حزب الله وجود أسلحة تابعة له في الحافلة، وقال الجيش اللبناني إن الكشف الميداني الأولي لم يُظهر أسلحة أو ذخائر، وإنه أوقف شخصين سوريين فرا من الحافلة قبل استهدافها، بحسب بي بي سي عربي.']
    if a['id']=='economy-jazan-refinery-vessel-hit-dec30':
        a['date']=DATE
        a['body']=a['body']+['## سقوط مقذوف',
          'وأعلن التحالف، الأربعاء، سقوط مقذوف أطلقته جماعة أنصار الله في منطقة جازان، بعد إعلانه اعتراض وتدمير صاروخين كروز وطائرتين مسيّرتين، وقال إن الجهات المختصة باشرت معاينة الموقع لتقييم الأضرار.',
          'وفي اليمن، قال متحدث باسم صحة الحوثيين إن غارة سعودية استهدفت مركبة في محافظة الضالع وأسفرت عن مقتل 12 شخصًا، من دون أن يصدر تأكيد مستقل فوري.']
    if a['id']=='world-trump-cuba-good-talks-conditions-dec30':
        a['date']=DATE
        a['body']=a['body']+['## «سخيف تمامًا»',
          'وفي تطور لاحق، وصف الرئيس الكوبي مزاعم واشنطن بوجود تهديد من المسيّرات بأنها «سخيفة تمامًا»، بحسب الجزيرة، فيما عرضت سويسرا التوسط في الأزمة مع تصاعد الانتقادات الأوروبية.']
for a in d['articles']:
    if a['id']!='world-hezbollah-denies-arms-tripoli-bus-dec30': a['featured']=False

d['breaking_ticker']=['حزب الله ينفي أسلحة في حافلة طرابلس والجيش يكشف','الإمارات: وساطة لتبادل 700 أسير بين روسيا وأوكرانيا','سويسرا تعرض التوسط في أزمة كوبا','ضربات روسية على كييف تضرر روضة أطفال']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks30n.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'30 ديسمبر 2026 | آخر مراجعة 9:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'29 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.7494,'sell':53.8494},
   {'code':'EUR','name':'اليورو','buy':57.3077,'sell':57.5651},
   {'code':'SAR','name':'الريال السعودي','buy':14.3217,'sell':14.3579},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.6333,'sell':14.6625},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':68.6219,'sell':68.9758}],
 'gold_rates':[{'label':'عيار 24','price':6343},{'label':'عيار 21','price':5550},{'label':'عيار 18','price':4757},{'label':'الجنيه الذهب','price':44400}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك. في فرق واضح بين بنوك مصرية عند 53.83/53.93 وبنوك خليجية عند 53.33–53.53.',
   'updated_date':'30/12/2026','updated_time':'21:10',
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
