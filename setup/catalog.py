# (category, handle, title, price) -- prices match mrkeyfob.com's single-copy prices, 2026-12-06
FOB=[('awid-fob','AWID fob (original)',25),('awid-fob-newer','AWID fob (newer)',25),('mircom-fob','Mircom fob',25),
('kantech-ioprox-fob','Kantech ioProx fob',20),('kantech-iosmart-ssf-fob','Kantech ioSmart SSF fob',60),('datawatch-fob','Datawatch fob',60),
('ict-fob','ICT fob',20),('cdvi-tag-ev2-fob','CDVI TAG-EV2 fob',40),('cdvi-ktag-fob','CDVI KTAG fob',30),('cdvi-btag-fob','CDVI BTAG fob',30),
('rbh-fob','RBH / RBH-D2 / RBH-D4 / E3D2 fob',40),('inner-range-fob','Inner Range fob',40),('gallagher-fob','Gallagher fob',40),
('hid-proxkey-ii-fob','HID ProxKey II fob',40),('hid-proxkey-iii-fob','HID ProxKey III fob',30),('hid-iclass-fob','HID iCLASS fob',60),('hid-seos-fob','HID Seos fob',40),
('salto-fob','Salto fob',60),('dormakaba-saflok-fob','Dormakaba / Saflok fob',40),('dormakaba-ev3-fob','Dormakaba EV3 fob',60),('vingcard-fob','Vingcard fob',40),
('schlage-fob','Schlage fob',30),('schlage-7610-fob','Schlage / XceedID 7610 fob',30),('schlage-9651-fob','Schlage 9651 fob',40),('schlage-9691-fob','Schlage 9691 fob',60),
('paradox-fob','Paradox fob',30),('eyeongate-fob','EYEonGATE fob',20),('idteck-dks-fob','IDTECK / DKS IDK50 / IPK50 fob',40),('keri-fob','Keri fob',40),
('securakey-radio-key-fob','SecuraKey Radio Key fob',30),('securakey-etag-fob','SecuraKey e*Tag fob',40),('pyramid-fob','Pyramid fob',40),('farpointe-fob','Farpointe Data fob',40),
('indala-fob','Indala fob',30),('watchnet-sit-fob','WatchNET Access SIT fob',30),('isonas-kf3-fob','Isonas KF-3 fob',20),('cansec-canprox-fob','Cansec CanProx Key II / III fob',20),
('capital-fire-fob','Capital Fire & Security fob',20),('other-key-fob','Other key fob',40)]
CARD=[('building-access-card','General building or office card',30),('hid-proxcard-ii','HID ProxCard II clamshell card',30),('pyramid-farpointe-card','Pyramid / Farpointe Data card',40),
('cansec-card','Cansec card',30),('datawatch-card','Datawatch card',30),('kantech-ioprox-card','Kantech ioProx card',20),('indala-flexkey-card','Indala FlexKey card',30),
('awid-card','AWID card',20),('keri-card','Keri card',40),('watchnet-sit-card','WatchNET Access SIT card',30),('securakey-etag-card','SecuraKey e*Tag card',40)]
UHF=[('maxtek-q100-tag','Maxtek Q-100 parking tag',40),('rosslare-uhf-tag','Rosslare parking tag',40),('nedap-upass-tag','Nedap UPass parking tag',40),
('dks-avi-tag','DKS AVI parking tag',40),('tagmaster-windshield-tag','TagMaster windshield tag',40),('tagmaster-iso-card','TagMaster ISO card',40),
('tres-uhf-tag','Tres parking tag',40),('dolphin-uhf-tag','Dolphin parking tag',40),('hid-iclass-uhf-tag','HID iCLASS UHF tag',80),
('awid-uhf-tag','AWID UHF windshield tag',80),('other-uhf-tag','Other parking tag',50)]
REMOTE=[('doorking-microplus-remote','DoorKing MicroPLUS remote',80),('linear-remote','Linear remote',35),('cdvi-remote','CDVI remote',45),
('monarch-318dopw1k-remote','Monarch 318DOPW1K remote',40),('keyscan-elvutoa-remote','Keyscan / Verex ELVUTOA remote',45),('condoplex-remote','Condoplex remote',45),
('act-wise-remote','Active Control Technology WISE remote',30),('act-ac3710t-remote','Active Control Technology AC3710T remote',30),('kantech-remote','Kantech remote',70),
('keyscan-ktx2-remote','Keyscan K-TX2 remote',70),('rbh-keri-mircom-remote','Farpointe / Keri / Mircom / RBH remote',70),('ict-remote','ICT remote',80)]
CATS={
 'fob':dict(items=FOB,type='Key fob copy',coll='key-fobs',collTitle='Key fobs',img='fob-teardrop-black',
   intro='A working copy of your {n}, programmed to open the same doors.',
   bullets=['Upload a photo of your fob, front and back','Give us the number printed on it, mail it in, or book a local visit','Every copy is tested before it ships. If we can\'t copy it, you get a full refund']),
 'card':dict(items=CARD,type='Key card copy',coll='key-cards',collTitle='Key cards',img='card-iso-white',
   intro='A working copy of your {n}, on a thin wallet card or a thick clamshell card.',
   bullets=['Upload a photo of both sides of your card','Give us the number printed on it, mail it in, or book a local visit','Every copy is tested before it ships. If we can\'t copy it, you get a full refund']),
 'uhf':dict(items=UHF,type='Parking tag copy',coll='parking-tags',collTitle='Parking tags',img='uhf-windshield-tag',
   intro='A copy of your {n} for long-range garage and gate readers.',
   bullets=['Upload a photo of your tag, front and back','Mail it in or book a local visit','We check your photo first. If your system can\'t be copied, you get a full refund']),
 'remote':dict(items=REMOTE,type='Remote copy',coll='remotes',collTitle='Garage and gate remotes',img='remote-4button-black',
   intro='A spare {n} programmed to match yours.',
   bullets=['Upload a photo of your remote, front and back, with the battery cover off if you can','Mail it in or book a local visit','We confirm your remote is supported before we start'])}

# Picture for each product: our own renders in /mnt/project-files/product-images/renders, matched per product in
# product-images-index.xlsx ("Mr Key Fob catalog" tab, refined by the "Brand reference" tab). Generic shapes, not brand photos.
IMAGES={
    'awid-fob': 'fob-teardrop-black',
    'awid-fob-newer': 'fob-teardrop-black',
    'mircom-fob': 'fob-teardrop-black',
    'kantech-ioprox-fob': 'keytag-gray',
    'kantech-iosmart-ssf-fob': 'fob-teardrop-black',
    'datawatch-fob': 'fob-teardrop-black',
    'ict-fob': 'fob-teardrop-black',
    'cdvi-tag-ev2-fob': 'fob-teardrop-black',
    'cdvi-ktag-fob': 'fob-teardrop-black',
    'cdvi-btag-fob': 'fob-teardrop-black',
    'rbh-fob': 'fob-teardrop-black',
    'inner-range-fob': 'fob-teardrop-black',
    'gallagher-fob': 'fob-teardrop-black',
    'hid-proxkey-ii-fob': 'fob-rectangle-gray',
    'hid-proxkey-iii-fob': 'fob-rectangle-gray',
    'hid-iclass-fob': 'fob-rectangle-gray',
    'hid-seos-fob': 'fob-teardrop-gray',
    'salto-fob': 'fob-teardrop-gray',
    'dormakaba-saflok-fob': 'fob-teardrop-black',
    'dormakaba-ev3-fob': 'fob-teardrop-black',
    'vingcard-fob': 'fob-teardrop-black',
    'schlage-fob': 'fob-teardrop-black',
    'schlage-7610-fob': 'fob-teardrop-black',
    'schlage-9651-fob': 'fob-teardrop-black',
    'schlage-9691-fob': 'fob-teardrop-black',
    'paradox-fob': 'fob-teardrop-black',
    'eyeongate-fob': 'fob-teardrop-black',
    'idteck-dks-fob': 'keytag-gray',
    'keri-fob': 'keytag-gray',
    'securakey-radio-key-fob': 'remote-4button-black',
    'securakey-etag-fob': 'fob-teardrop-black',
    'pyramid-fob': 'fob-teardrop-black',
    'farpointe-fob': 'fob-teardrop-gray',
    'indala-fob': 'fob-teardrop-black',
    'watchnet-sit-fob': 'fob-teardrop-black',
    'isonas-kf3-fob': 'fob-teardrop-black',
    'cansec-canprox-fob': 'fob-teardrop-black',
    'capital-fire-fob': 'fob-teardrop-black',
    'other-key-fob': 'fob-teardrop-black',
    'building-access-card': 'card-iso-white',
    'hid-proxcard-ii': 'card-clamshell-white',
    'pyramid-farpointe-card': 'card-iso-white',
    'cansec-card': 'card-iso-white',
    'datawatch-card': 'card-iso-white',
    'kantech-ioprox-card': 'card-iso-white',
    'indala-flexkey-card': 'card-iso-white',
    'awid-card': 'card-iso-white',
    'keri-card': 'card-iso-white',
    'watchnet-sit-card': 'card-iso-white',
    'securakey-etag-card': 'card-iso-white',
    'maxtek-q100-tag': 'uhf-windshield-tag',
    'rosslare-uhf-tag': 'uhf-windshield-tag',
    'nedap-upass-tag': 'uhf-windshield-tag',
    'dks-avi-tag': 'uhf-windshield-tag',
    'tagmaster-windshield-tag': 'uhf-windshield-tag',
    'tagmaster-iso-card': 'card-iso-white',
    'tres-uhf-tag': 'uhf-windshield-tag',
    'dolphin-uhf-tag': 'uhf-windshield-tag',
    'hid-iclass-uhf-tag': 'uhf-windshield-tag',
    'awid-uhf-tag': 'uhf-windshield-tag',
    'other-uhf-tag': 'uhf-windshield-tag',
    'doorking-microplus-remote': 'remote-4button-black',
    'linear-remote': 'remote-4button-gray',
    'cdvi-remote': 'remote-4button-black',
    'monarch-318dopw1k-remote': 'remote-4button-black',
    'keyscan-elvutoa-remote': 'remote-4button-black',
    'condoplex-remote': 'remote-4button-black',
    'act-wise-remote': 'remote-4button-black',
    'act-ac3710t-remote': 'remote-4button-black',
    'kantech-remote': 'remote-4button-black',
    'keyscan-ktx2-remote': 'remote-4button-black',
    'rbh-keri-mircom-remote': 'remote-4button-black',
    'ict-remote': 'remote-4button-black',
}
# Genuine product photos (from the matching Mr Key Fob listings; Chris has their permission, 2026-12-23) are in
# setup/images/photos/<handle>.jpg. A product with a photo uses it; the rest fall back to the render in IMAGES.
import os as _os
_PHOTOS = _os.path.join(_os.path.dirname(__file__), 'images', 'photos')
def image_for(handle, fallback):
    if _os.path.exists(_os.path.join(_PHOTOS, handle + '.jpg')):
        return 'photos/' + handle
    return IMAGES.get(handle, fallback)

AUTH='You must own this key or be authorized by your building or property manager to copy it.'
TM='Brand names identify the systems our copies work with. digilocksmith is not affiliated with them.'
def products():
    out=[]
    for cid,c in CATS.items():
        for h,t,p in c['items']:
            out.append(dict(cat=cid,handle=h,title=t,price=p,type=c['type'],coll=c['coll'],img=image_for(h,c['img']),
              intro=c['intro'].format(n=t.replace('Other ','') if not t.startswith('Other') else t.lower().replace('other ','')),bullets=c['bullets']))
    return out
