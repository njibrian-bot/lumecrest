# Fabric data from the Lumecrest collection decks: (source image, [(code, name, light), ...])
def g(t): return [tuple((x.split('|')+['',''])[:3]) for x in t.split(';')]
HONEY=[
 dict(id='h16',title='5/8" (16 mm) fabrics',note='Ten colours, with blackout and dim-out options.',src=[('honey8',g('1001;1002;1003;1004;1005;2001;2002;2003;2004;2005'))]),
 dict(id='h25',title='1" (25 mm) fabrics',note='Fifteen solids, textures and prints.',src=[('honey21',g('YX2504;YX2505;YX2506;YX2507;YX2508;YX2509;YX2511;YX2512;YX2513;YX2518;YX2519;YX2523;YX2522;YX2521;YX2520'))]),
 dict(id='h38',title='1 1/2" (38 mm) fabrics',note='Light-filtering and blackout colours in the largest cell.',src=[
  ('honey27',g('YX3811|White|Light filtering;YX3812|Cream|Light filtering;YX3813|Brown|Light filtering;YX3814|Blue|Light filtering;YX3815|Grey|Light filtering;YX3816|Semi-Sheer White|;YX3817|Pearl White|Blackout;YX3818|Soft Ivory|Blackout')),
  ('honey28',g('YX3821|Cocoa|Blackout;YX3822|Dusk Blue|Blackout;YX3823|Warm Grey|Blackout;YX3824|Shimmer White|Light filtering;YX3825|Shimmer Beige|Light filtering;YX3826|Golden Brown|Light filtering;YX3827|Misty Lavender|Light filtering;YX3828|Midnight Spark|Light filtering')),
  ('honey29',g('YX3831|Snow White|Light filtering;YX3832|Dusty Lavender|Light filtering;YX3833|Opal White|Light filtering;YX3834|Dove Grey|Light filtering;YX3841|Cloud White|Blackout;YX3842|Dusty Lavender|Blackout;YX3851|Black|Light filtering;YX3852|Charcoal|Blackout')),
  ('honey30',g('HPD-66101|Crisp White|Blackout;HPD-66102|Warm Oat|Blackout;HPD-66109|Platinum Grey|Blackout;HPD-65002|Linen Beige|Light filtering;HPD-65102|Linen Beige|Blackout'))]),
 dict(id='hsky',title='Skylight fabrics',note='For skylights, balconies and greenhouses.',src=[('honey20',g('YX2514;YX2515;YX2516;YX2517;YX2524;YX3825;YX3827;YX3828;YX2535;YX3824;YX2536;YX2537;YX2501;YX2502;YX2503'))]),
]
def sp(*a): return dict(zip(('Composition','Thickness','Maximum finished width','Weight','Colourfastness'),a))
ROLLER=[
 dict(id='scrummy',title='Scrummy-Soft',light='Blackout',spec=sp('100% polyester','0.35 mm','113" (287 cm)','210 g/m²','Grade 4 or better'),src=[('roller4',g('A1201|Fabric Pearl;A1202|Fabric Beige;A1203|Fabric Light Grey;A1204|Fabric Dark Grey')),('roller6',g('A1205|Fabric Black'))]),
 dict(id='bouvardia',title='Bouvardia',light='Blackout',spec=sp('100% polyester','0.60 mm','113" (287 cm)','320 g/m²','Grade 6 or better'),src=[('roller7',g('A1207|Frost White;A1208|Oat;A1211|Slate;A1212|Graphite')),('roller8',g('A1209|Flax;A1210|Mist'))]),
 dict(id='maze-bo',title='Maze',light='Blackout',spec=sp('100% polyester','0.60 mm','113" (287 cm)','425 g/m²','Grade 6 or better'),src=[('roller10',g('A1311|Jacquard White;A1312|Jacquard Beige;A1313|Jacquard Silver;A1314|Jacquard Charcoal Grey'))]),
 dict(id='gunny-bo',title='Gunny',light='Blackout',spec=sp('100% polyester','0.50 mm','99" (251 cm)','330 g/m²','Grade 6 or better'),src=[('roller12',g('A814|Linen Beige;A1401|Linen White;A902|Foggy Grey'))]),
 dict(id='panda',title='Panda',light='Blackout',spec=sp('100% polyester','0.45 mm','113" (287 cm)','360 g/m²','Grade 6 or better'),src=[('roller15',g('A801|Pure White;A804|Plaster Grey;A8012|Champagne;A8013|Mushroom')),('roller17',g('A8015|Neutral Grey'))]),
 dict(id='koala',title='Koala',light='Blackout',spec=sp('100% polyester','0.31 mm','113" (287 cm)','320 g/m²','Grade 6 or better'),src=[('roller18',g('A511|Vinyl Pearl;A515|Vinyl Mist Grey;A516|Vinyl Steel Grey;A517|Vinyl Taupe')),('roller20',g('A518|Vinyl Midnight Black;A519|Vinyl Alabaster'))]),
 dict(id='maze-lf',title='Maze',light='Light filtering',spec=sp('100% polyester','0.50 mm','113" (287 cm)','240 g/m²','Grade 6 or better'),src=[('roller21',g('A3864|Jacquard Beige;A3866|Jacquard Black;A3867|Jacquard White;A3869|Jacquard Grey'))]),
 dict(id='bermuda',title='Bermuda',light='Light filtering',spec=sp('100% polyester','0.45 mm','113" (287 cm)','210 g/m²','Grade 6 or better'),src=[('roller23',g('A1470|Plain White;A1472|Dune;A1473|Taupe;A1474|Stone')),('roller24',g('A14711|Graphite'))]),
 dict(id='gunny-lf',title='Gunny',light='Light filtering',spec=sp('100% polyester','0.40 mm','99" (251 cm)','195 g/m²','Grade 6 or better'),src=[('roller26',g('A811|Linen White;A812|Linen Beige'))]),
 dict(id='solar5',title='Solar screen, 5% open',light='Solar screen',spec=sp('25% polyester, 75% PVC','0.55 mm','113" (287 cm)','410 g/m²','Grade 7/8'),src=[('roller28',g('A201|White 5%;A202|Beige 5%;A203|Silver 5%;A204|Grey 5%')),('roller29',g('A205|Black 5%;A206|Mocha 5%'))]),
 dict(id='solar3',title='Solar screen, 3% open',light='Solar screen',spec=sp('25% polyester, 75% PVC','0.62 mm','113" (287 cm)','420 g/m²','Grade 7/8'),src=[('roller32',g('A3101|White 3%;A3102|Beige 3%;A3103|Grey 3%;A3105|Black 3%'))]),
 dict(id='solar1',title='Solar screen, 1% open',light='Solar screen',spec=sp('25% polyester, 75% PVC','0.62 mm','113" (287 cm)','420 g/m²','Grade 7/8'),src=[('roller33',g('A1101|White 1%;A1102|Beige 1%;A1103|Grey 1%;A1105|Black 1%'))]),
]
def z(w,so,sh): return {'Composition':'100% polyester','Solid band':so,'Sheer band':sh,'Maximum size':'113" × 149" (287 × 380 cm)','Weight':w+' g/m²','Colourfastness':'Grade 6 or better'}
ZEBRA=[
 dict(id='matte',title='Matte Elegance',light='Room darkening',spec=z('190','3.94"','2.76"'),src=[('zebra11',g('RRT5104|Matte Coffee;RRT5105|Matte Ivory;RRT5106|Matte White;RRT5110|Matte Black')),('zebra13',g('RRT5102|Matte Slate Grey;RRT5103|Matte Silver Grey'))]),
 dict(id='linear',title='Linear Weave',light='Room darkening',spec=z('160','3.35"','2.17"'),src=[('zebra17',g('DAG8001|Greyish White;DAG8002|Natural Beige;DAG8003|Heather Grey;DAG8004|Mocha Brown'))]),
 dict(id='alpine',title='Alpine Slub',light='Light filtering',spec=z('132','4.92"','3.15"'),src=[('zebra15',g('RRT2105|Alpine White;RRT2106|Alpine Beige;RRT2107|Alpine Grey;RRT2108|Alpine Mocha'))]),
 dict(id='minimalist',title='Minimalist',light='Light filtering',spec=z('115','3.15"','1.97"'),src=[('zebra18',g('DAB2401|Pure White;DAB2403|Soft Ivory;DAB2405|Mist Grey;DAB2406|Stone Grey')),('zebra19',g('DAB2408|Warm Taupe;DAB2412|Charcoal'))]),
 dict(id='pebble',title='Pebble Grid',light='Light filtering',spec=z('161','2.95"','1.97"'),src=[('zebra21',g('DAG32001|Pebble White;DAG32002|Pebble Beige;DAG32003|Pebble Grey;DAG32004|Pebble Black'))]),
 dict(id='twill',title='Twill Shade',light='Light filtering',spec=z('90','2.95"','1.97"'),src=[('zebra23',g('DAG89101|Twill White;DAG89102|Twill Beige')),('zebra24',g('DAG89103|Twill Sand;DAG89104|Twill Mist Grey;DAG89105|Twill Slate Grey;DAG89106|Twill Black'))]),
 dict(id='wave',title='Wave Grain',light='Light filtering',spec=z('120','2.95"','1.97"'),src=[('zebra27',g('DAG89001|Shimmer Snow;DAG89002|Shimmer Taupe')),('zebra26',g('DAG89003|Shimmer Alabaster;DAG89004|Shimmer Mist;DAG89005|Shimmer Slate;DAG89006|Shimmer Onyx'))]),
 dict(id='drizzle',title='Drizzle',light='Light filtering',spec=z('125','3.15"','1.97"'),src=[('zebra30',g('YM01|Drizzle White;YM02|Drizzle Beige;YM07|Drizzle Sand;YM08|Drizzle Grey;YM09|Linen Beige;YM10|Drizzle Black;YM11|Drizzle Dark Grey'))]),
 dict(id='botanical',title='Botanical Accent',light='Light filtering',note='Decorative fabrics with leaf and flower motifs. Ask us for sizes and specifications.',src=[('zebra28',g('BE501;BE503')),('zebra29',[None]+g('RRT2103;BL5807'))]),
]
