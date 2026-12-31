# -*- coding: utf-8 -*-
import json, re, subprocess
from collections import Counter
A='data/articles.json'
d=json.load(open(A,encoding='utf-8')); arts=d['articles']; existing={a['id'] for a in arts}
CR=json.load(open('data/image-credits.json',encoding='utf-8'))
DATE='2026-12-31T13:00:00+02:00'; AUTH='قسم الأخبار'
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
new.append(art('world-aljazeera-cameraman-killed-gadarif-dec31','world',
 'مقتل مصور الجزيرة الطيب حسن في هجوم مسيّرات على فندق في القضارف السودانية',
 'سرب مسيّرات هاجم مواقع في المدينة لليوم الثاني على التوالي، واستهدف فندق الربوة الذي يقيم فيه صحفيون، فيما تصدت المضادات لطائرة ثالثة.',
 ['أفادت مصادر محلية لبي بي سي بمقتل مصور قناة الجزيرة، الطيب حسن، متأثرًا بجراح أصيب بها جراء هجوم بطائرات مسيّرة استهدف مواقع في مدينة القضارف شرقي السودان.',
  'وقالت المصادر إن سربًا من المسيّرات هاجم مواقع في المدينة لليوم الثاني على التوالي، وإن الهجوم استهدف فندق الربوة الذي يقيم فيه عدد من الصحفيين، وإن الفندق تعرض لهجوم بطائرتين مسيّرتين، فيما تصدت المضادات الأرضية التابعة للجيش السوداني لطائرة ثالثة.',
  '## إدانة',
  'ونعت الجزيرة مصورها، في وقت تتزايد فيه المخاوف على سلامة الصحفيين في السودان مع استمرار الحرب وتكرار استهداف المدن بالمسيّرات.',
  'ويأتي الحادث في وقت تتواصل فيه المعارك بين الجيش وقوات الدعم السريع، مع نزوح واسع من مناطق القتال وتصاعد التوتر على الحدود مع إثيوبيا.'],
 'assets/img/sudan.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/ck8ddgr7dz2no',
 featured=True,breaking=True,tags=['السودان','الجزيرة','صحفيون']))
new.append(art('world-turkiye-tour-bus-crash-23-dead-dec31','world',
 'سقوط حافلة سياحية في شرق تركيا: 23 قتيلًا و25 مصابًا',
 'الحافلة كانت تقل سياحًا متجهين إلى جورجيا للاحتفال برأس السنة، وانزلقت عن طريق جليدي في منطقة تورتوم بأرضروم، وأردوغان يعد بتحقيق شامل.',
 ['أعلنت الحكومة التركية مقتل 23 شخصًا على الأقل وإصابة 25 آخرين في حادث سقوط حافلة سياحية على طريق سريع شرقي تركيا، بحسب بي بي سي عربي.',
  'وقال وزير الداخلية مصطفى تشيفتجي إن الحافلة انقلبت في منطقة «تورتوم» بمحافظة أرضروم الجبلية، وإنها كانت تقل سياحًا من شرق تركيا إلى جورجيا للاحتفال برأس السنة، قبل أن تنزلق عن طريق جليدي في وقت مبكر الخميس.',
  '## تحقيق شامل',
  'وتعهد الرئيس رجب طيب أردوغان بإجراء تحقيق شامل في الحادث «المأساوي»، وقال إن التحقيقات التي باشرتها السلطات ستُجرى بكل شفافية.'],
 'assets/img/rain.jpg','بي بي سي عربي',
 'https://www.bbc.com/arabic/articles/c6x22w5w40ygo',
 tags=['تركيا','حوادث','سياحة']))
new.append(art('world-kashmir-avalanche-28-dead-dec31','world',
 'انهيار ثلجي في كشمير: 28 قتيلًا ونحو 60 تحت الثلوج',
 'الانهيار ضرب قرية غوند غول شيخ في منطقة جوريز، وفرق الإنقاذ تواصل البحث في ظروف جوية صعبة.',
 ['ارتفعت حصيلة قتلى الانهيار الثلجي الذي ضرب قرية غوند غول شيخ في منطقة جوريز بكشمير الخاضعة للهند إلى 28 شخصًا على الأقل، بحسب الجزيرة.',
  'وقال مسؤولون إن نحو 60 شخصًا دفنوا تحت الثلوج، وإن فرق الإنقاذ تواصل العمل في ظروف جوية صعبة مع استمرار تساقط الثلوج.',
  '## موجة ثلوج',
  'ويأتي الحادث بعد أيام من موجة ثلوج كثيفة عطّلت النقل في سريناغار والمناطق الجبلية، وأسفرت عن مقتل جنود هنود في انهيارات سابقة.'],
 'assets/img/new-quake.jpg','الجزيرة',
 'https://www.aljazeera.com/news/liveblog/2026/12/31/live-about-60-feared-dead-as-avalanche-hits-india-administered-kashmir',
 tags=['كشمير','انهيار ثلجي','كوارث']))
new.append(art('world-iran-navy-seven-tankers-fire-hormuz-dec31','world',
 'الجيش الإيراني: احتراق 7 ناقلات نفط شرق هرمز.. والإجمالي 13 في ليلتين',
 'البحرية الإيرانية قالت إن الناقلات اصطدمت بألغام بحرية في منطقة محظورة شرق المضيق، في تصعيد خطير على أحد أهم ممرات الطاقة في العالم.',
 ['أعلنت القوات البحرية للجيش الإيراني، الخميس، اشتعال النيران في 7 ناقلات نفط جراء اصطدامها بألغام بحرية شرق مضيق هرمز، ليرتفع إجمالي الناقلات التي اشتعلت فيها النيران في المنطقة خلال الليلتين الماضيتين إلى 13 ناقلة، بحسب وكالة «تسنيم» نقلًا عن CNN بالعربية.',
  'ونقلت الوكالة عن البحرية قولها إن الناقلات دخلت «المنطقة المحظورة» شرق المضيق بين الحادية عشرة والنصف مساء الأربعاء والثانية صباحًا.',
  '## تحذير من «وعود ترامب»',
  'وحذرت البحرية الإيرانية من الاعتماد على «وعود» الرئيس الأمريكي دونالد ترامب بشأن تأمين الملاحة، في وقت تتزايد فيه حوادث استهداف ناقلات الغاز والنفط في المنطقة.'],
 'assets/img/hormuz.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2026/12/31/the-iranian-military-7-oil-tankers-fire-strait-of-hormuz-trump',
 tags=['هرمز','إيران','نفط']))
new.append(art('economy-oil-prices-spike-iran-strikes-dec31','economy',
 'أسعار النفط تقفز أكثر من 4% بعد تقارير عن ضربات أمريكية جديدة على إيران',
 'خام برنت ارتفع بعد تقارير عن احتمال استئناف واشنطن عمليات قتالية واسعة، في وقت تتواصل فيه حوادث الناقلات في هرمز.',
 ['قفزت أسعار النفط أكثر من 4%، مع ارتفاع خام برنت، بعد تقارير عن أن إدارة ترامب قد تستأنف عمليات قتالية واسعة ضد إيران، بحسب الجزيرة.',
  'ويأتي الارتفاع في وقت تشهد فيه منطقة مضيق هرمز تصعيدًا غير مسبوق، مع احتراق 13 ناقلة نفط في ليلتين وإعلان إيران عن ألغام بحرية شرق المضيق.',
  '## أثر على الأسواق',
  'ويمر عبر هرمز نحو خمس إمدادات النفط العالمية، ما يجعل أي تعطل فيه ملفًا حساسًا لأسعار الطاقة والتضخم في الاقتصادات الكبرى.'],
 'assets/img/dollars.jpg','الجزيرة',
 'https://www.aljazeera.com/economy/2026/12/31/oil-prices-spike-after-reports-trump-considering-new-strikes-on-iran',
 tags=['نفط','إيران','اقتصاد']))
new.append(art('world-4400-died-missing-at-sea-2026-dec31','world',
 'الأمم المتحدة: 4400 قتيل أو مفقود في البحر خلال 2026',
 'المفوضية السامية للاجئين قالت إن الوفيات في مسارات المتوسط ارتفعت 15% إلى 2233، مع استمرار الرحلات المحفوفة بالمخاطر.',
 ['قالت المفوضية السامية للأمم المتحدة لشؤون اللاجئين إن ما لا يقل عن 4400 شخص لقوا حتفهم أو فُقدوا في البحر خلال عام 2026، بحسب الجزيرة.',
  'وأظهرت البيانات أن عدد الوفيات والمفقودين في مسارات البحر المتوسط ارتفع بنسبة 15% ليصل إلى 2233 شخصًا.',
  '## رحلات محفوفة بالمخاطر',
  'وتأتي الأرقام في وقت تتزايد فيه القيود على مسارات الهجرة، ما يدفع كثيرين إلى ركوب قوارب متهالكة عبر طرق أطول وأخطر بين شمال أفريقيا وأوروبا.'],
 'assets/img/stock.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/31/at-least-4400-died-or-missing-at-sea-in-2026-un-refugee-agency-says',
 tags=['لاجئون','هجرة','الأمم المتحدة']))
new.append(art('world-hezbollah-protesters-block-roads-central-bank-dec31','world',
 'أنصار حزب الله يقطعون طرقًا قرب مصرف لبنان المركزي',
 'احتجاجات على خلفية أزمة مصرفية وسياسية، والمصرف المركزي في قلب الخلاف بين الحزب والحكومة اللبنانية.',
 ['قطع أنصار حزب الله طرقًا قرب مصرف لبنان المركزي في بيروت، في احتجاج يأتي وسط خلاف متصاعد بين الحزب والحكومة، بحسب الجزيرة.',
  'ويأتي التصعيد بعد يوم من إغلاق طرق رئيسية في العاصمة احتجاجًا على ضربة إسرائيلية استهدفت حافلة في البداوي شمال طرابلس، والتي نفى حزب الله وجود أسلحة فيها.',
  '## أزمة مصرفية',
  'ويعيش لبنان أزمة مصرفية ومالية حادة منذ 2019، ويشكل ملف الودائع والمصرف المركزي نقطة خلاف سياسي مستمرة بين الأطراف.'],
 'assets/img/beirut-protests.jpg','الجزيرة',
 'https://www.aljazeera.com/news/2026/12/31/hezbollah-protesters-block-roads-near-lebanons-central-bank',
 tags=['لبنان','حزب الله','احتجاجات']))
new.append(art('economy-qatar-oman-deescalation-navigation-dec31','economy',
 'قطر وعُمان تبحثان خفض التصعيد.. والدوحة تتحدث عن حرية الملاحة',
 'الدوحة ومسقط بحثتا سبل تهدئة التوتر في المنطقة وحماية الملاحة في هرمز، في وقت تتصاعد فيه حوادث استهداف الناقلات.',
 ['بحثت قطر وسلطنة عُمان سبل خفض التصعيد في المنطقة، وحرية الملاحة في مضيق هرمز، بحسب CNN بالعربية.',
  'وقالت الدوحة إن حماية الملاحة في المضيق مسألة حيوية لأمن الطاقة العالمي، في وقت تتصاعد فيه حوادث استهداف ناقلات الغاز والنفط.',
  '## وساطة خليجية',
  'وتأتي المحادثات في إطار مساعٍ خليجية لتهدئة التوتر بين واشنطن وطهران، بعد سلسلة حوادث استهدفت ناقلات قطرية في مياه الخليج.'],
 'assets/img/doha.jpg','CNN بالعربية',
 'https://arabic.cnn.com/middle-east/article/2026/12/31/qatar-oman-discuss-escalation-doha-freedom-of-navigation',
 tags=['قطر','عمان','ملاحة']))
new=[a for a in new if a['id'] not in existing]
d['articles']=new+arts

for a in d['articles']:
    if a['id']=='world-trump-cuba-good-talks-conditions-dec30':
        a['date']=DATE
        a['body']=a['body']+['## «ندوب نفسية عميقة»',
          'وقال الرئيس الكوبي إن الهجوم الأمريكي خلّف «ندوبًا نفسية عميقة» لدى السكان، بحسب CNN بالعربية، فيما نشر تقييم استخباراتي وصفته واشنطن بأنه يوضح قدرات المسيّرات الكوبية.',
          'وأصدرت السفارة الأمريكية في كوبا تحذيرًا أمنيًا ثالثًا، مع بقاء أمريكيين في الجزيرة.']
    if a['id']=='world-hezbollah-protesters-block-roads-central-bank-dec31':
        a['featured']=False
for a in d['articles']:
    if a['id']!='world-aljazeera-cameraman-killed-gadarif-dec31': a['featured']=False

d['breaking_ticker']=['مقتل مصور الجزيرة الطيب حسن في هجوم على فندق بالقضارف','23 قتيلًا في سقوط حافلة سياحية شرق تركيا','انهيار ثلجي في كشمير: 28 قتيلًا','إيران: احتراق 13 ناقلة نفط شرق هرمز في ليلتين']
json.dump(d,open(A,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('articles:',len(d['articles']),'added:',len(new))

banks=[(b['name'],b['buy'],b['sell'],b['time']) for b in json.load(open('/tmp/banks31p.json',encoding='utf-8'))]
buys=[b[1] for b in banks]; sells=[b[2] for b in banks]
pair,num=Counter(zip(buys,sells)).most_common(1)[0]
prices={'updated_at':DATE,'updated_label':'31 ديسمبر 2026 | آخر مراجعة 1:00 م',
 'currency':{'source':'البنك المركزي المصري','url':'https://www.cbe.org.eg/ar/economic-research/statistics/exchange-rates',
   'note':'متوسط أسعار السوق بالجنيه المصري، وأرقام البنك المركزي تُنشر بعد نهاية يوم العمل.','data_date':'30 ديسمبر 2026'},
 'gold':{'source':'جولد بيليون (goldbullioneg.com)','url':'https://goldbullioneg.com/',
   'note':'سعر الشراء من المحل بالجنيه المصري، والأسعار تُحدَّث لحظيًا على الموقع. العيارات للجرام، والجنيه الذهب للقطعة.'},
 'currencies':[{'code':'USD','name':'الدولار الأمريكي','buy':53.4217,'sell':53.5217},
   {'code':'EUR','name':'اليورو','buy':56.6590,'sell':56.9096},
   {'code':'SAR','name':'الريال السعودي','buy':14.2325,'sell':14.2648},
   {'code':'AED','name':'الدرهم الإماراتي','buy':14.5432,'sell':14.5740},
   {'code':'GBP','name':'الجنيه الإسترليني','buy':67.8669,'sell':68.1920}],
 'gold_rates':[{'label':'عيار 24','price':6366},{'label':'عيار 21','price':5570},{'label':'عيار 18','price':4774},{'label':'الجنيه الذهب','price':44560}],
 'bank_usd':{'source':'تا3ويم — أسعار البنوك','url':'https://ta3weem.com/ar/currency-exchange-rates/USD-EGP',
   'note':'أسعار الدولار من 23 بنكًا كما تعرضها صفحة تا3ويم، حسب التوقيت الموضح لكل بنك. في فرق واضح بين بنوك مصرية عند 53.83/53.93 وبنوك خليجية عند 53.40–53.65.',
   'updated_date':'31/12/2026','updated_time':'12:25',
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
