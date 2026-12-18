"""Checks the Course map step with a simulated TAMU AI Chat: streamed replies, drafting in parts, resuming after an error,
the schedule with a spring break, the alignment matrix, and the checks.
The simulated service drops any long request that is not streamed, the way a gateway timeout would.
Run: python3 tests/course_map.py [path-to-chrome]. Add --no-stream to check the fallback when streaming is refused, --cut to check a reply that stops partway, or --long to check a reply that is too long. Needs Playwright for Python. No real key is used."""
import asyncio, functools, http.server, json, pathlib, re, sys, threading
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
PORT = 8765
APP = f'http://localhost:{PORT}/index.html'  # served like GitHub Pages; browsers do not reliably keep saves for pages opened from a file
NO_STREAM = '--no-stream' in sys.argv
LONG = '--long' in sys.argv  # the reply for module 3 is too long once; the app must say so, and Try again must finish
CUT = '--cut' in sys.argv  # the first streamed reply stops partway, then the service recovers
args = [a for a in sys.argv[1:] if not a.startswith('--')]
CHROME = args[0] if args else None
N = 5
INTAKE = {'prefix': 'MGMT', 'number': '363', 'credits': '3', 'title': 'Organizational Behavior', 'catalog': 'Sample catalog description.',
          'cloStatus': 'yes', 'clo': ['Explain sample idea A.', 'Apply sample idea B.'], 'plo': ['Program outcome 1'], 'vision': 'Sample vision.',
          'modules': str(N), 'start': '2027-01-19', 'end': '2027-03-26', 'breaks': 'Spring break: March 1 to March 5, 2027',
          'openDay': 'Monday', 'openTime': '00:00', 'dueDay': 'Sunday', 'dueTime': '23:59', 'postDay': 'Wednesday',
          'format': 'Online with live sessions', 'live': 'Tuesdays, 6:00 to 7:00 p.m. CT', 'liveRequired': 'yes', 'iname': 'Sample Instructor', 'iemail': 'instructor@example.edu',
          'story': 'yes', 'aiPractice': True}

def core():
    mods = [{'n': i, 'title': f'Topic {i}', 'overview': 'Overview.'} for i in range(1, N + 1)]
    return {'dcos': [{'id': f'DCO{j}', 'text': f'Outcome {j}', 'clos': [1 if j < 3 else 2], 'plos': [1]} for j in range(1, 9)],  # 8: the app must ask for 3 to 6
            'modules': mods, 'groups': [{'name': 'Getting Started', 'weight': 5}, {'name': 'Assignments', 'weight': 55}, {'name': 'Discussions', 'weight': 40}],
            'majorProject': None, 'live': {'day': 'Tuesday', 'time': '18:00', 'minutes': 60}, 'notes': ['Sample note.']}

def objectives():
    return {'modules': [{'n': i, 'objectives': [{'id': f'{i}.{k}', 'text': f'Analyze item {k}', 'bloom': 'Analyze', 'dcos': [f'DCO{(i + k) % 5 + 1}']} for k in (1, 2, 3)]} for i in range(1, N + 1)],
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
    return {'n': n, 'activities': a, 'materials': [{'find': 'A peer-reviewed study on sample topic.', 'type': 'article', 'objectives': [f'{n}.1'], 'status': 'Optional', 'minutes': 60, 'searchTerms': ['sample topic', 'teams'], 'facultyItem': False}],
            'create': [], 'otherMinutes': 180 if n != 5 else 30, 'study': None,
            'practice': {'cases': [{'title': 'Case', 'bloom': 'Apply', 'summary': 's'}], 'instructions': 'Practice text.', 'backup': 'Backup text.'} if n == 1 else None}

def serve():
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
    h.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('localhost', PORT), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv

async def main():
    calls = {'n': 0, 'fail_once': True, 'plain': 0, 'stream': 0, 'second': 0}
    async def handle(route):
        url = route.request.url
        if url.endswith('/models'):
            return await route.fulfill(json={'data': [{'id': 'test-model'}]})
        body = json.loads(route.request.post_data)
        prompt = body['messages'][1]['content']; calls['n'] += 1
        if 'chat-api.tamu.ai' in url: calls['second'] += 1
        if body.get('stream'):
            calls['stream'] += 1
            if NO_STREAM: return await route.fulfill(status=400, json={'detail': 'streaming not supported'})
        else:
            calls['plain'] += 1
            if not NO_STREAM: return await route.abort('connectionreset')  # a long request that is not streamed times out
        if 'Revise them to between 3 and 6' in prompt:
            calls['fixDco'] = calls.get('fixDco', 0) + 1
            out = {'dcos': [{'id': f'DCO{j}', 'text': f'Outcome {j}', 'clos': [1 if j < 3 else 2], 'plos': [1]} for j in range(1, 6)]}
        elif 'That draft has these problems' in prompt:
            calls['fixMod'] = calls.get('fixMod', []) + [int(re.search(r'YOUR EARLIER DRAFT OF MODULE (\d+)', prompt).group(1))]
            n = calls['fixMod'][-1]; fixed = mod(n); fixed['otherMinutes'] = 180
            if 'same set of activity types' in prompt:  # answer a variety request with a different mix
                fixed['activities'][1]['type'] = 'Quiz'; fixed['activities'][1]['rubric'] = []
            out = {'modules': [fixed]}
        elif 'Plan these modules now' in prompt:
            calls['lastBatch'] = prompt
            if calls['fail_once'] and 'Planthesemodulesnow:[{"n":3' in prompt.replace(' ', '').replace('\n', ''):
                calls['fail_once'] = False
                return await route.fulfill(status=429, body='{}')
            if LONG and not calls.get('long') and 'Planthesemodulesnow:[{"n":3' in prompt.replace(' ', '').replace('\n', ''):
                calls['long'] = calls.get('long', 0) + 1
                sse = 'data: ' + json.dumps({'choices': [{'delta': {'content': '{"modules": [{"n": 3, "activities": ['}, 'finish_reason': None}]}) + '\n\n'
                sse += 'data: ' + json.dumps({'choices': [{'delta': {}, 'finish_reason': 'length'}]}) + '\n\ndata: [DONE]\n\n'
                return await route.fulfill(status=200, headers={'content-type': 'text/event-stream'}, body=sse)
            ns = [int(x) for x in re.findall(r'"n":(\d+),"title"', prompt.split('Plan these modules now:')[1].replace(' ', ''))]
            out = {'modules': [mod(n) for n in ns]}
        elif 'Write the module objectives' in prompt:
            out = objectives()
        else:
            out = core()
        txt = json.dumps(out)
        if body.get('stream'):
            parts = [txt[i:i + 400] for i in range(0, len(txt), 400)]
            sse = ''.join('data: ' + json.dumps({'choices': [{'delta': {'content': x}, 'finish_reason': None}]}) + '\n\n' for x in parts)
            if CUT and calls['stream'] == 1:
                return await route.fulfill(status=200, headers={'content-type': 'text/event-stream'}, body=sse[: len(sse) // 2])
            sse += 'data: ' + json.dumps({'choices': [{'delta': {}, 'finish_reason': 'stop'}]}) + '\n\n'
            sse += 'data: ' + json.dumps({'choices': [], 'usage': {'prompt_tokens': 1000, 'completion_tokens': 500, 'total_tokens': 1500}}) + '\n\ndata: [DONE]\n\n'
            return await route.fulfill(status=200, headers={'content-type': 'text/event-stream'}, body=sse)
        await route.fulfill(json={'choices': [{'message': {'content': txt}, 'finish_reason': 'stop'}]})
    async with async_playwright() as p:
        b = await p.chromium.launch(**({'executable_path': CHROME} if CHROME else {}), args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 1100, 'height': 900}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.route(re.compile(r'https://chat(-api)?\.tamu\.ai/.*'), handle)
        proj = {'version': 1, 'stage': 2, 'intake': INTAKE, 'prefilled': [], 'map': None, 'banner': None}
        await pg.add_init_script(f"if(location.hostname==='localhost'&&!localStorage.getItem('tcb.testSeeded')){{localStorage.setItem('tcb.testSeeded','1');localStorage.setItem('tcb.welcomed','1');localStorage.setItem('tcb.key','sk-test');localStorage.setItem('tcb.ai',JSON.stringify({{model:'test-model',working:'https://chat.tamu.ai/api'}}));localStorage.setItem('tcb.project.v1',{json.dumps(json.dumps(proj))});}}")
        await pg.goto(APP); await pg.wait_for_timeout(200)
        await pg.click('nav.steps button[data-step="2"]')
        await pg.click('#btnDraft'); await pg.wait_for_selector('#btnResume:not(.hidden)', timeout=10000)
        if CUT:
            print('after cut-off:', await pg.inner_text('#progStatus'))
            await pg.click('#btnResume'); await pg.wait_for_selector('#btnResume:not(.hidden)', timeout=10000)
        print('after error:', await pg.inner_text('#progStatus'))
        print('saved modules before resume:', await pg.evaluate("JSON.parse(localStorage.getItem('tcb.project.v1')).map.modules.filter(Boolean).length"))
        if LONG:
            await pg.click('#btnResume'); await pg.wait_for_selector('#btnResume:not(.hidden)', timeout=10000)
            print('after too-long reply:', await pg.inner_text('#progStatus'))
        await pg.click('#btnResume'); await pg.wait_for_selector('#mapView.map', timeout=10000)
        print('outcome fix requests:', calls.get('fixDco', 0), '| module fix requests:', calls.get('fixMod', []))
        print('too-long replies:', calls.get('long', 0), '| status line:', await pg.inner_text('#mapView .row .status'))
        print('calls:', calls['n'], '| streamed:', calls['stream'], '| not streamed:', calls['plain'], '| sent to second address:', calls['second'])
        checks = await pg.inner_text('.checks'); print('CHECKS:\n' + checks)
        sched = await pg.inner_text('table:has(caption:text("Week-by-week schedule"))'); print('SCHEDULE:\n' + sched)
        print('matrix rows:', await pg.locator('table:has(caption:text("Alignment matrix")) tbody tr').count())
        print('workload table:', (await pg.inner_text('table:has(caption:text("Workload by module"))')).replace('\n', ' | '))
        print('materials table:', (await pg.inner_text('table:has(caption:text("Module 1 suggested materials"))')).replace('\n', ' | '))
        print('no citations or links asked for:', 'Never name a specific article' in calls.get('lastBatch', ''))
        print('Optional shown anywhere:', 'Optional' in await pg.inner_text('#mapView'))
        print('CLO verbatim:', 'Explain sample idea A.' in await pg.inner_text('#mapView'))
        await pg.reload(); await pg.wait_for_selector('nav.steps button[data-step="2"]:not([disabled])', timeout=20000); await pg.click('nav.steps button[data-step="2"]'); await pg.wait_for_selector('#mapView.map', timeout=20000)
        print('map shown after reload:', await pg.is_visible('#mapView'))
        print('page errors:', errs)
        await b.close()
srv = serve()
asyncio.run(main())
srv.shutdown()
