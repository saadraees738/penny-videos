import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from gen import *
cols={'Brazil':(90,200,90),'Argentina':(110,190,255),'Peru':(255,110,110),'Colombia':(255,215,70),'Bolivia':(190,120,255),'Venezuela':(255,150,60),'Chile':(240,90,150),'Paraguay':(70,210,200),'Ecuador':(250,230,110),'Guyana':(150,220,90),'Uruguay':(120,160,255),'Suriname':(255,170,120)}
labels={n:n for n in cols}
build('south_america.jpg','SOUTH AMERICA','12 COUNTRIES · 1 CONTINENT',-60,-17,10.9,cols,None,labels,
 [('COUNTRIES','12'),('LARGEST','BRAZIL'),('LANDLOCKED','BOLIVIA & PARAGUAY')],
 minlab=8,sizeboost=1.5,label_pos={'Chile':(-77.5,-38),'Brazil':(-53,-10),'Venezuela':(-65.8,7.6),'Colombia':(-73.8,2.8),'Uruguay':(-49.5,-34.8),'Argentina':(-65,-35)},
 extra_labels=[('Atlantic Ocean',-33,-30,24,(235,245,255)),('Pacific Ocean',-84,-25,24,(235,245,255)),('Caribbean Sea',-72,14.5,18,(235,245,255))])
