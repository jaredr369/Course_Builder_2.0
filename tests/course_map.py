"""Checks the Course map step with a simulated TAMU AI Chat: drafting in parts, resuming after an error,
the schedule with a spring break, the alignment matrix, and the checks.
Run: python3 tests/course_map.py [path-to-chrome]. Needs Playwright for Python. No real key is used."""
import asyncio, json, pathlib, re, sys
from playwright.async_api import async_playwright
APP = (pathlib.Path(__file__).resolve().parent.parent / 'index.html').as_uri()
CHROME = sys.argv[1] if len(sys.argv) > 1 else None
N = 5
INTAKE = {'prefix': 'MGMT', 'number': '363', 'credits': '3', 'title': 'Organizational Behavior', 'catalog': 'Sample catalog description.',
          'cloStatus': 'yes', 'clo': ['Explain sample idea A.', 'Apply sample idea B.'], 'plo': ['Program outcome 1'], 'vision': 'Sample vision.',
          'modules': str(N), 'start': '2027-01-19', 'end': '2027-03-26', 'breaks': 'Spring break: March 1 to March 5, 2027',
          'openDay': 'Monday', 'openTime': '00:00', 'dueDay': 'Sunday', 'dueTime': '23:59', 'postDay': 'Wednesday',
          'format': 'Online with live sessions', 'live': 'Tuesdays, 6:00 to 7:00 p.m. CT', 'iname': 'Sample Instructor', 'iemail': 'instructor@example.edu',
          'story': 'yes', 'aiPractice': True}

def core():
    mods = [{'n': i, 'title': f'Topic {i}', 'overview': 'Overview.', 'objectives': [
        {'id': f'{i}.{k}', 'text': f'Analyze item {k}', 'bloom': 'Analyze', 'dcos': [f'DCO{(i + k) % 5 + 1}']} for k in (1, 2, 3)]} for i in range(1, N + 1)]
    return {'dcos': [{'id': f'DCO{j}', 'text': f'Outcome {j}', 'clos': [1 if j < 3 else 2], 'plos': [1]} for j in range(1, 6)],
            'modules': mods, 'groups': [{'name': 'Getting Started', 'weight': 5}, {'name': 'Assignments', 'weight': 55}, {'name': 'Discussions', 'weight': 40}],
            'majorProject': None, 'live': {'day': 'Tuesday', 'time': '18:00'}, 'notes': ['Sample note.'],
            'story': {'organization': {'name': 'Sample Co', 'description': 'A fictional firm.'}, 'protagonists': [{'name': 'Ana', 'role': 'Manager', 'description': 'New manager.'}],
                      'finalChallenge': 'Final.', 'modules': [{'n': i, 'setting': 'Office', 'obstacle': f'Obstacle {i}'} for i in range(1, N + 1)]}}

def lv(p):
    return [{'name': 'Exemplary', 'points': p, 'description': 'a'}, {'name': 'Proficient', 'points': p - 2, 'description': 'b'},
            {'name': 'Developing', 'points': p - 4, 'description': 'c'}, {'name': 'Beginning', 'points': 1, 'description': 'd'}]

def mod(n):
    a = [{'type': 'Assignment', 'title': f'Memo {n}', 'description': 'Write.', 'points': 20, 'group': 'Assignments', 'format': 'Individual',
          'objectives': [f'{n}.1', f'{n}.2'], 'bloom': 'Analyze', 'minutes': 300, 'rubric': [{'criterion': 'A', 'levels': lv(10)}, {'criterion': 'B', 'levels': lv(10)}]},
         {'type': 'Discussion', 'title': f'Talk {n}', 'description': 'Discuss.', 'points': 10, 'group': 'Discussions', 'format': 'Individual',
          'objectives': [f'{n}.3'], 'bloom': 'Analyze', 'minutes': 90, 'rubric': [{'criterion': 'A', 'levels': lv(10)}]}]
    if n % 2: a[1]['type'] = 'Discussion'
    else: a[0]['type'] = 'Group Assignment'; a[0]['format'] = 'Group'; a[0]['group'] = 'Assignments'
    return {'n': n, 'activities': a, 'materials': [{'citation': 'Author, A. (2024). Sample. Publisher.', 'url': 'https://example.org/x', 'access': 'open', 'status': 'Optional', 'minutes': 60}],
            'create': [], 'otherMinutes': 180 if n != 5 else 30, 'study': None,
            'practice': {'cases': [{'title': 'Case', 'bloom': 'Apply', 'summary': 's'}], 'instructions': 'Practice text.', 'backup': 'Backup text.'} if n == 1 else None}

async def main():
    calls = {'n': 0, 'fail_once': True}
    async def handle(route):
        url = route.request.url
        if url.endswith('/models'):
            return await route.fulfill(json={'data': [{'id': 'test-model'}]})
        body = json.loads(route.request.post_data)
        prompt = body['messages'][1]['content']; calls['n'] += 1
        if 'Plan these modules now' in prompt:
            if calls['fail_once'] and '"n":3' in prompt.replace(' ', ''):
                calls['fail_once'] = False
                return await route.fulfill(status=429, body='{}')
            ns = [int(x) for x in re.findall(r'"n":(\d+),"title"', prompt.split('Plan these modules now:')[1].replace(' ', ''))]
            out = {'modules': [mod(n) for n in ns]}
        else:
            out = core()
        await route.fulfill(json={'choices': [{'message': {'content': json.dumps(out)}, 'finish_reason': 'stop'}]})
    async with async_playwright() as p:
        b = await p.chromium.launch(**({'executable_path': CHROME} if CHROME else {}), args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1100, 'height': 900}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.route(re.compile(r'https://chat(-api)?\.tamu\.ai/.*'), handle)
        proj = {'version': 1, 'stage': 2, 'intake': INTAKE, 'prefilled': [], 'map': None, 'banner': None}
        await pg.add_init_script(f"if(!sessionStorage.getItem('seeded')){{sessionStorage.setItem('seeded','1');localStorage.setItem('tcb.welcomed','1');localStorage.setItem('tcb.key','sk-test');localStorage.setItem('tcb.ai',JSON.stringify({{model:'test-model'}}));localStorage.setItem('tcb.project.v1',{json.dumps(json.dumps(proj))});}}")
        await pg.goto(APP); await pg.wait_for_timeout(200)
        await pg.click('nav.steps button[data-step="2"]')
        await pg.click('#btnDraft'); await pg.wait_for_selector('#btnResume:not(.hidden)', timeout=10000)
        print('after error:', await pg.inner_text('#progStatus'))
        print('saved modules before resume:', await pg.evaluate("JSON.parse(localStorage.getItem('tcb.project.v1')).map.modules.filter(Boolean).length"))
        await pg.click('#btnResume'); await pg.wait_for_selector('#mapView.map', timeout=10000)
        print('calls:', calls['n'])
        checks = await pg.inner_text('.checks'); print('CHECKS:\n' + checks)
        sched = await pg.inner_text('table:has(caption:text("Week-by-week schedule"))'); print('SCHEDULE:\n' + sched)
        print('matrix rows:', await pg.locator('table:has(caption:text("Alignment matrix")) tbody tr').count())
        print('Optional shown anywhere:', 'Optional' in await pg.inner_text('#mapView'))
        print('CLO verbatim:', 'Explain sample idea A.' in await pg.inner_text('#mapView'))
        await pg.reload(); await pg.wait_for_selector('nav.steps button[data-step="2"]:not([disabled])'); await pg.click('nav.steps button[data-step="2"]'); await pg.wait_for_selector('#mapView.map', timeout=5000)
        print('map shown after reload:', await pg.is_visible('#mapView'))
        print('page errors:', errs)
        await b.close()
asyncio.run(main())
