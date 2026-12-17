import re, json, html, sys
import xml.etree.ElementTree as ET
R = sys.argv[1]; OUT = sys.argv[2]
NS = {'c':'http://canvas.instructure.com/xsd/cccv1p0'}
def t(e, tag):
    x = e.find('c:'+tag, NS); return x.text if x is not None and x.text else ''
def body_of(path):
    s = open(path, encoding='utf-8').read()
    m = re.search(r'<body[^>]*>(.*)</body>', s, re.S); b = m.group(1) if m else s
    st = re.search(r'name="workflow_state" content="(\w+)"', s)
    ti = re.search(r'<title>(.*?)</title>', s, re.S)
    return b.strip(), (st.group(1) if st else 'active'), html.unescape(ti.group(1)) if ti else ''
def fix(b): return b.replace('$IMS-CC-FILEBASE$/course_image/', 'course_image/')
man = open(R+'/imsmanifest.xml').read()
res = {m.group(1): m.group(3) for m in re.finditer(r'<resource identifier="(\w+)" type="([^"]+)"(?: href="([^"]*)")?', man)}
# groups
ag = ET.parse(R+'/course_settings/assignment_groups.xml').getroot()
groups = {g.get('identifier'): t(g,'title') for g in ag.findall('c:assignmentGroup', NS)}
# rubrics
rr = ET.parse(R+'/course_settings/rubrics.xml').getroot(); rubrics = {}
for r in rr.findall('c:rubric', NS):
    crit = []
    for c in r.find('c:criteria', NS).findall('c:criterion', NS):
        crit.append({'name': t(c,'description'), 'points': float(t(c,'points')), 'ratings': [
            {'label': t(x,'description'), 'desc': t(x,'long_description'), 'points': float(t(x,'points'))}
            for x in c.find('c:ratings', NS).findall('c:rating', NS)]})
    rubrics[r.get('identifier')] = {'title': t(r,'title'), 'criteria': crit, 'total': float(t(r,'points_possible'))}
def asg_of(a):
    if a is None: return None
    rid = t(a,'rubric_identifierref')
    return {'points': t(a,'points_possible'), 'submission': t(a,'submission_types'), 'group': groups.get(t(a,'assignment_group_identifierref'),''),
            'groupwork': t(a,'has_group_category')=='true' or t(a,'group_category')!='', 'rubric': rubrics.get(rid)}
items = {}
# pages
for rid, href in res.items():
    if href and href.startswith('wiki_content/'):
        b, st, ti = body_of(R+'/'+href)
        items[rid] = {'id': rid, 'kind':'page', 'slug': href.split('/')[-1][:-5], 'title': ti, 'body': fix(b), 'published': st=='active'}
# assignments
for rid, href in res.items():
    if href and re.match(r'g\w+/[^/]+\.html$', href) and href.split('/')[0]==rid:
        b, st, ti = body_of(R+'/'+href)
        a = ET.parse(R+f'/{rid}/assignment_settings.xml').getroot()
        items[rid] = {'id': rid, 'kind':'assignment', 'title': t(a,'title'), 'body': fix(b), 'asg': asg_of(a), 'published': t(a,'workflow_state')=='published'}
# discussions via meta files
import glob, os
for f in glob.glob(R+'/g*.xml'):
    m = ET.parse(f).getroot()
    if not m.tag.endswith('topicMeta'): continue
    tid = t(m,'topic_id'); top = ET.parse(R+f'/{tid}.xml').getroot()
    tns = {'d':'http://www.imsglobal.org/xsd/imsccv1p1/imsdt_v1p1'}
    title = top.find('d:title', tns).text; text = top.find('d:text', tns).text or ''
    items[tid] = {'id': tid, 'kind':'discussion', 'title': title, 'body': fix(text), 'asg': asg_of(m.find('c:assignment', NS)), 'published': t(m,'workflow_state')=='active'}
# quizzes
for d in glob.glob(R+'/g*/assessment_meta.xml'):
    qid = d.split('/')[-2]; m = ET.parse(d).getroot()
    q = ET.parse(R+f'/{qid}/assessment_qti.xml').getroot(); Q='{http://www.imsglobal.org/xsd/ims_qtiasiv1p2}'
    qs = []
    for it in q.iter(Q+'item'):
        txt = it.find(f'{Q}presentation/{Q}material/{Q}mattext').text
        labs = it.findall(f'.//{Q}response_label')
        ch = [l.find(f'.//{Q}mattext').text for l in labs]; ids = [l.get('ident') for l in labs]
        corr = None
        for v in it.iter(Q+'varequal'): corr = ids.index(v.text) if v.text in ids else None
        pts = ''
        for f2 in it.iter(Q+'qtimetadatafield'):
            if f2.find(Q+'fieldlabel').text == 'points_possible': pts = f2.find(Q+'fieldentry').text
        qs.append({'text': txt, 'choices': ch, 'correct': corr, 'points': pts})
    a = m.find('c:assignment', NS)
    items[qid] = {'id': qid, 'kind':'quiz', 'title': t(m,'title'), 'body': fix(t(m,'description')), 'asg': asg_of(a) or {'points': t(m,'points_possible'),'submission':'online_quiz','group':'','groupwork':False,'rubric':None},
                  'attempts': t(m,'allowed_attempts'), 'questions': qs, 'published': t(m,'available')=='true'}
# modules
mm = ET.parse(R+'/course_settings/module_meta.xml').getroot(); mods = []
for mo in mm.findall('c:module', NS):
    its = []
    for i in mo.find('c:items', NS).findall('c:item', NS):
        ct = t(i,'content_type')
        if ct == 'ContextModuleSubHeader': its.append({'sub': t(i,'title')})
        elif t(i,'identifierref') in items:
            ref = t(i,'identifierref'); its.append({'ref': ref})
            if t(i,'workflow_state') != 'active': items[ref]['published'] = False
    mods.append({'id': mo.get('identifier'), 'title': t(mo,'title'), 'published': t(mo,'workflow_state')=='active', 'items': its})
cs = open(R+'/course_settings/course_settings.xml').read()
front = [k for k,v in items.items() if v.get('slug')=='course-home'][0]
D = {'front': front, 'items': items, 'modules': mods, 'title': 'Course Template (Texas A&M)'}
js = json.dumps(D, ensure_ascii=False).replace('</', '<\\/')
tpl = open(os.path.dirname(__file__)+'/preview_shell.html', encoding='utf-8').read()
open(OUT,'w',encoding='utf-8').write(tpl.replace('/*DATA*/null', js))
print(len(items), 'items', [ (m['title'], len(m['items'])) for m in mods])
missing = [i for i in items.values() if i['kind']=='quiz' and any(q['correct'] is None for q in i['questions'])]
print('quiz missing correct', [m['id'] for m in missing])
