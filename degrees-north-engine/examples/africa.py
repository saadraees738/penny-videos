import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from gen import *
R={'N':((255,150,40),'North Africa'),'W':((90,200,90),'West Africa'),'C':((170,110,230),'Central Africa'),'E':((240,80,90),'East Africa'),'S':((60,150,240),'Southern Africa')}
reg={'N':['Morocco','Algeria','Tunisia','Libya','Egypt','Sudan'],
'W':['Mauritania','Senegal','Gambia','Guinea-Bissau','Guinea','Sierra Leone','Liberia',"Côte d'Ivoire",'Mali','Burkina Faso','Ghana','Togo','Benin','Niger','Nigeria','Cabo Verde'],
'C':['Chad','Central African Rep.','Cameroon','Eq. Guinea','Gabon','Congo','Dem. Rep. Congo','São Tomé and Principe'],
'E':['Ethiopia','Eritrea','Djibouti','Somalia','Somaliland','Kenya','Uganda','Rwanda','Burundi','Tanzania','S. Sudan','Madagascar','Malawi','Mozambique','Zambia','Zimbabwe','Comoros','Mauritius','Seychelles'],
'S':['South Africa','Namibia','Botswana','Lesotho','eSwatini','Swaziland','Angola']}
fills={};labels={}
for k,v in reg.items():
    for n in v:
        fills[n]=R[k][0]; labels[n]=n
fills['W. Sahara']=(255,150,40)
labels.update({'Central African Rep.':'C.A.R.','Dem. Rep. Congo':'DR Congo','Congo':'Congo','Eq. Guinea':'Eq. Guinea',"Côte d'Ivoire":"Côte d'Ivoire",'Burkina Faso':'Burkina','Sierra Leone':'S. Leone','Guinea-Bissau':'G-Bissau','Somaliland':'','São Tomé and Principe':'','Cabo Verde':'','S. Sudan':'S. Sudan','Eswatini':'','eSwatini':''})
labels={k:v for k,v in labels.items() if v}
build('africa.jpg','AFRICA','54 COUNTRIES · 5 REGIONS',16,1.0,11.6,fills,None,labels,
 [('COUNTRIES','54'),('LARGEST COUNTRY','ALGERIA'),('MOST POPULOUS','NIGERIA')],
 legend=[(R[k][0],R[k][1]) for k in 'NWCES'],minlab=9,sizeboost=1.35,legend_xy=(40,880),
 label_pos={'Algeria':(3,28),'Libya':(18,27),'Egypt':(29.5,26.5),'Sudan':(29,15),'Chad':(18.5,15.5)},
 extra_labels=[('Atlantic Ocean',-14,-3,24,(235,245,255)),('Indian Ocean',56,-20,24,(235,245,255)),('Mediterranean Sea',16,34.2,20,(235,245,255))])
