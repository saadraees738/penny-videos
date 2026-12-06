import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from gen import *
EU=['Austria','Belgium','Bulgaria','Croatia','Cyprus','Czechia','Denmark','Estonia','Finland','France','Germany','Greece','Hungary','Ireland','Italy','Latvia','Lithuania','Luxembourg','Malta','Netherlands','Poland','Portugal','Romania','Slovakia','Slovenia','Spain','Sweden']
NON=['Norway','Iceland','United Kingdom','Switzerland','Serbia','Albania','Macedonia','Montenegro','Bosnia and Herz.','Kosovo','Moldova','Ukraine','Belarus','Russia','Turkey','Andorra','Monaco','San Marino','Liechtenstein','Vatican']
Y=(255,214,40);G=(120,210,100)
fills={n:Y for n in EU}; fills.update({n:G for n in NON})
labels={n:n for n in EU+NON}
labels.update({'United Kingdom':'UK','Bosnia and Herz.':'Bosnia','Macedonia':'N. Macedonia','Czechia':'Czechia'})
build('europe_eu.jpg','EUROPEAN UNION','27 MEMBER STATES',14,52.3,19.5,fills,None,labels,
 [('FOUNDED','1993 (MAASTRICHT TREATY)'),('LARGEST MEMBER','FRANCE (BY AREA)'),('SMALLEST MEMBER','MALTA')],
 legend=[(Y,'EU member'),(G,'Non-EU country')],minlab=14,label_pos={'Norway':(8.6,61.3),'Sweden':(15.6,61.5),'Finland':(26.5,63.5)},
 extra_labels=[('North Sea',2.5,56,22,(235,245,255)),('Baltic Sea',19.5,57,20,(235,245,255)),('Black Sea',34,43.5,20,(235,245,255)),('Mediterranean Sea',16,35.2,24,(235,245,255)),('Atlantic Ocean',-10,45,26,(235,245,255))])
