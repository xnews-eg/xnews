# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-30T17:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-israel-drone-strike-bus-tripoli-dec30','world',
 'مسيّرة إسرائيلية تستهدف حافلة في البداوي شمال طرابلس.. والجيش يقول إنها «شحنة أسلحة لحزب الله»',
 'الوكالة الوطنية اللبنانية قالت إن المسيّرة أطلقت ثلاثة صواريخ على حافلة بلوحة سورية من دون إصابات، وسائقها ومساعده في قبضة الأمن اللبناني.',
 ['أعلن الجيش الإسرائيلي، الأربعاء، أنه نفّذ ضربة استهدفت شحنة أسلحة قال إنها كانت مخصصة لحزب الله في منطقة طرابلس شمال لبنان، بحسب بي بي سي عربي.',
  'وأفادت الوكالة الوطنية للإعلام بأن طائرة مسيّرة إسرائيلية استهدفت بثلاثة صواريخ حافلة لنقل الركاب تحمل لوحة تسجيل سورية على الطريق السريع في منطقة البداوي، من دون تسجيل إصابات.',
  '## إخماد الحريق',
  'وقالت الوكالة إن الصاروخ الأول لم يصب الحافلة مباشرة، ما أتاح للسائق ومساعده الترجل منها، وإن القوى الأمنية اللبنانية أوقفت الاثنين، فيما نشرت وسائل إعلام محلية فيديو للحظة إصابة المسيّرة للحافلة من المقدمة واشتعال النيران فيها.',
  'وأشار الجيش الإسرائيلي إلى أن «الشحنة نُقلت بسيارة مدنية، وهذا دليل إضافي على استخدام حزب الله للأصول المدنية»، في وقت يتصاعد فيه التوتر في لبنان مع إغلاق أنصار الحزب طرقًا رئيسية في بيروت.'],
 'assets/img/new-beqaa.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/cvx220g5zzkeo',
 featured=True,breaking=True,tags=['لبنان','إسرائيل','حزب الله']))
new.append(art('world-ethiopia-criticizes-egypt-sudan-dec30','world',
 'إثيوبيا تنتقد مصر والسودان وتحذر من شن هجمات على أراضيها',
 'أديس أبابا قالت إنها ليست طرفًا في حرب السودان، واتهمت أطرافًا بالسعي لجرّها إلى الصراع، مع تصاعد التوتر على الحدود واتهامات بدعم «الدعم السريع».',
 ['قالت الحكومة الإثيوبية إنها ليست طرفًا في الحرب في السودان، ووجهت انتقادات إلى مصر والسودان، محذرة من شن هجمات على أراضيها، بحسب CNN بالعربية.',
  'ويأتي ذلك مع تصاعد التوتر على الحدود بين السودان وإثيوبيا، حيث تتهم الخرطوم أديس أبابا بدعم قوات الدعم السريع، وهو ما تنفيه الحكومة الإثيوبية.',
  '## نزوح واسع',
  'ونزح آلاف من ولاية القضارف شرقي السودان خلال الأيام الماضية، وحذرت الأمم المتحدة من «عواقب مدمرة» إذا لم يتوقف القتال، في وقت تتزايد فيه حساسية الملف الحدودي بين البلدين.'],
 'assets/img/sudan.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2026/12/30/ethiopia-criticizes-egypt-and-sudan-rsf-attacks',
 tags=['إثيوبيا','السودان','مصر']))
new.append(art('world-germany-questions-legality-cuba-strikes-dec30','world',
 'ألمانيا تشكك في شرعية الضربات الأمريكية على كوبا.. ثالث دولة في الناتو تنتقدها',
 'برلين قالت إن الضربات لا أساس لها في القانون الدولي، بعد فرنسا وبريطانيا، في وقت تتواصل فيه الانتقادات الدولية للعملية.',
 ['قالت ألمانيا إن الضربات الأمريكية على كوبا ليس لها أساس في القانون الدولي، لتصبح ثالث دولة في حلف الناتو تنتقد الهجوم بعد فرنسا وبريطانيا، بحسب الجزيرة.',
  'وكان الرئيس الأمريكي دونالد ترامب قال إن الضربات استهدفت منشآت عسكرية في هافانا بسبب «برنامج مسيّرات وصواريخ» مزعوم.',
  '## موقف أوروبي متشدد',
  'ويأتي الموقف الألماني في وقت يتباين فيه الموقف الغربي، بين دول تطالب بأدلة على التهديد المزعوم وأخرى تكتفي بالدعوة إلى التهدئة، ما يعمق العزلة الدبلوماسية لواشنطن في الملف.'],
 'assets/img/parliament.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/30/germany-questions-legality-of-us-strikes-on-cuba',
 tags=['كوبا','ألمانيا','ناتو']))
new.append(art('odd-tourist-parachutes-tower-of-pisa-dec30','odd',
 'سائح يتجاوز الحواجز ويقفز بالمظلة من برج بيزا المائل',
 'الرجل دخل بتذكرة عادية ثم تجاوز حواجز السلامة الداخلية وقفز من طابق علوي وهبط بسلام على العشب، قبل أن توقفه الشرطة وتضبط معداته.',
 ['استخدم سائح تذكرة دخول عادية لبرج بيزا المائل في إيطاليا، ثم تجاوز حواجز السلامة الداخلية وقفز بالمظلة من طابق علوي وهبط بسلام على العشب، بحسب الجزيرة.',
  'وبعد الحادث، تتبعت الشرطة الرجل وضبطت معداته وأحالته إلى السلطات القضائية.',
  '## مخاوف السلامة',
  'ويُعد البرج أحد أشهر المعالم السياحية في إيطاليا، وتفرض إدارة الموقع قيودًا صارمة على الدخول والتحرك داخله بسبب ميوله الشهير وضيق الممرات.'],
 'assets/img/madrid-gran-via.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/30/tourist-bypasses-security-and-parachutes-from-tower-of-pisa',
 tags=['إيطاليا','سياحة','طرايف']))
new.append(art('sports-santos-goalkeeper-diogenes-dies-dec30','sports',
 'وفاة حارس سانتوس ديوجينيس عن 25 عامًا بعد حادث قارب سريع',
 'الحارس البرازيلي أصبح أساسيًا في 2026 وخاض 14 مباراة في الدوري، قبل أن يتوفى إثر حادث بحري راح ضحيته أيضًا نجله ووالدته.',
 ['توفي حارس مرمى سانتوس البرازيلي ديوجينيس عن 25 عامًا، بعد حادث قارب سريع، بحسب الجزيرة.',
  'وكان الحارس قد أصبح أساسيًا في تشكيلة الفريق خلال 2026، وخاض 14 مباراة في الدوري البرازيلي، وذكرت تقارير أن نجله ووالدته توفيا في الحادث نفسه.',
  '## حزن في البرازيل',
  'وأثارت الوفاة تعاطفًا واسعًا في الأوساط الكروية البرازيلية، في وقت تستعد فيه الأندية لانطلاق الموسم الجديد.'],
 'assets/img/stadium.jpg','الجزيرة',
 'https://www.aljazeera.com/sports/2026/12/30/santos-goalkeeper-diogenes-missing-speedboat-accident-rio',
 tags=['البرازيل','سانتوس','رياضة']))
new.append(art('economy-spicejet-extends-flight-suspension-dec30','economy',
 'سبايس جيت الهندية تمدد تعليق رحلاتها حتى 21 يناير',
 'الشركة ألغت كل رحلاتها من 5 ديسمبر، ومؤسسها المشارك يقول إن مفاوضات جارية لإنقاذها وسط أزمة مالية حادة.',
 ['مددت شركة الطيران الهندية «سبايس جيت» تعليق كل رحلاتها حتى 21 يناير، بعد إلغائها الرحلات من 5 ديسمبر/كانون الأول، بحسب الجزيرة.',
  'وقال المؤسس المشارك للشركة إن مفاوضات جارية لإنقاذها، وسط أزمة مالية حادة وضغوط من الموردين والمطارات.',
  '## أثر على السوق',
  'وتُعد الشركة واحدة من كبرى شركات الطيران منخفضة التكلفة في الهند، ويؤثر تعليق رحلاتها على آلاف المسافرين ويرفع أسعار التذاكر في خطوط داخلية مزدحمة.'],
 'assets/img/airport-board.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/indian-airline-spicejet-extends-flight-suspensions-as-financial-woes-deepen',
 tags=['الهند','طيران','اقتصاد']))
new.append(art('odd-train-hits-suv-new-york-dec30','odd',
 'قطار يصطدم بسيارة عالقة على القضبان في نيويورك',
 'مشاهد وثقت لحظة اصطدام القطار بسيارة SUV عالقة على قضبان السكة، لتدور في الهواء وتصطدم بحاجز المزلقان، والسلطات تقول إن السائق نجا.',
 ['وثّقت مشاهد لحظة اصطدام قطار بسيارة SUV عالقة على قضبان السكة في نيويورك، ما أدى إلى دوران السيارة في الهواء وارتطامها بحاجز المزلقان، بحسب الجزيرة.',
  'وقالت السلطات إن السائق تمكن من مغادرة السيارة قبل الاصطدام، وإن الحادث لم يسفر عن إصابات خطيرة.',
  '## حوادث المزلقانات',
  'وتتكرر حوادث تعطل السيارات على القضبان في الولايات المتحدة، ما يدفع إدارات النقل إلى حملات توعية بضرورة ترك السيارة والابتعاد فورًا عند تعطلها على المزلقان.'],
 'assets/img/train.jpg','الجزيرة',
 'https://www.aljazeera.com/video/newsfeed/2026/12/30/train-crashes-into-suv-stuck-on-railway-tracks-in-new-york',
 tags=['أمريكا','حوادث','قطارات']))
new.append(art('world-ben-gvir-knesset-child-rights-head-dec30','world',
 'تعيين بن غفير رئيسًا للجنة حقوق الطفل في الكنيست يثير انتقادات',
 'نائب من حزب «الديمقراطيين» قال إن تولي «إرهابي مُدان» رئاسة اللجنة «لا معنى له»، في خطوة أثارت جدلًا داخل إسرائيل.',
 ['أثار تعيين إيتمار بن غفير رئيسًا للجنة حقوق الطفل في الكنيست انتقادات واسعة، بحسب الجزيرة.',
  'وقال النائب يائير فينك من حزب «الديمقراطيين» إن تولي «إرهابي مُدان» رئاسة اللجنة «لا معنى له»، في إشارة إلى سجل بن غفير القانوني.',
  '## جدل سياسي',
  'ويأتي التعيين في وقت يشهد فيه المشهد السياسي الإسرائيلي استقطابًا حادًا، مع تحضيرات لانتخابات مبكرة وتزايد الانتقادات لتوزيع المناصب البرلمانية.'],
 'assets/img/parliament.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/30/ben-gvir-appointment-head-of-knesset-child-rights-body-draws-criticism',
 tags=['إسرائيل','الكنيست','سياسة']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='economy-jazan-refinery-vessel-hit-dec30':
        a['date']=DATE
        a['body']=a['body']+['## حصيلة متباينة',
          'وفي وقت أعلن التحالف اعتراض صاروخين ومسيّرتين، قال الحوثيون إن 12 شخصًا قُتلوا في غارات، بحسب بي بي سي عربي، في ظل تبادل الاتهامات حول الضحايا المدنيين.']
    if a['id']=='world-germany-leverkusen-building-collapse-dec29':
        a['date']=DATE
        a['body']=a['body']+['## شبهة جناية',
          'وفي تطور لاحق، قالت الشرطة الألمانية إنها تشتبه في أن الانفجار الذي سبق انهيار المبنى في ليفركوزن كان متعمدًا، وإن الحصيلة ارتفعت إلى ثمانية قتلى، بحسب الجزيرة.']
    if a['id']=='world-lebanon-bekaa-strikes-dec27':
        a['date']=DATE
        a['body']=a['body']+['## توتر في بيروت',
          'وفي بيروت، قطع أنصار حزب الله طرقًا رئيسية الأربعاء، في تصعيد للتوتر بعد ضربة إسرائيلية على حافلة في البداوي شمال طرابلس، بحسب الجزيرة.']
    if a['id']=='world-trump-cuba-good-talks-conditions-dec30':
        a['date']=DATE
        a['body']=a['body']+['## ألمانيا تشكك',
          'وانضمت ألمانيا إلى فرنسا وبريطانيا في التشكيك في شرعية الضربات، وقالت إنها «لا أساس لها في القانون الدولي»، لتصبح ثالث دولة في الناتو تنتقد الهجوم، بحسب الجزيرة.']
for a in d['articles']:
    if a['id']!='world-israel-drone-strike-bus-tripoli-dec30': a['featured']=False

d['breaking_ticker']=['مسيّرة إسرائيلية تستهدف حافلة في البداوي شمال طرابلس','إثيوبيا تحذر مصر والسودان من هجمات على أراضيها','ألمانيا: ضربات كوبا لا أساس لها في القانون الدولي','سائح يقفز بالمظلة من برج بيزا']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks30e.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'30 ديسمبر 2026 | آخر مراجعة 5:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'29 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.7494,'sell':53.8494},
   {'code':'EUR','name':'اليورو','buy':57.3077,'sell':57.5651},
   {'code':'SAR','name':'الريال السعودي','buy':14.3217,'sell':14.3579},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.6333,'sell':14.6625},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':68.6219,'sell':68.9758}],
 'gold_rates':[{'label':'عيار 24','price':6354},{'label':'عيار 21','price':5560},{'label':'عيار 18','price':4766},{'label':'الجنيه الذهب','price':44480}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك. في فرق واضح بين بنوك مصرية عند 53.83/53.93 وبنوك خليجية عند 53.33–53.53.',
   'updated_date':'30/12/2026','updated_time':'17:06',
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
