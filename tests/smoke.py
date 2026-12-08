from playwright.sync_api import sync_playwright
from pathlib import Path
import base64
root=Path(__file__).resolve().parents[1]
try:
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
  page=browser.new_page(viewport={'width':1440,'height':1000});errors=[]
  page.set_default_timeout(5000);page.on('pageerror',lambda e:errors.append(str(e)))
  # In-memory DOM harness: this environment blocks file and HTTP navigation.
  def load(q):
   q.evaluate("""() => {const store={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>store[k]??null,setItem:(k,v)=>store[k]=String(v),removeItem:k=>delete store[k]}})}""")
   q.set_content('<meta name="viewport" content="width=device-width, initial-scale=1"><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>')
   q.add_style_tag(content=(root/'style.css').read_text())
   q.add_script_tag(content=(root/'data.js').read_text().replace('https://www2.ufjf.br/','https://example.invalid/'))
   q.add_script_tag(content=(root/'pv-index.js').read_text())
   q.add_script_tag(content=(root/'sim2d.js').read_text())
   q.add_script_tag(content=(root/'binary-data.js').read_text())
   q.add_script_tag(content=(root/'materials.js').read_text())
   q.add_script_tag(content=(root/'app.js').read_text().replace('assets/mark.svg','data:image/svg+xml;base64,'+base64.b64encode((root/'assets/mark.svg').read_bytes()).decode()))
  load(page)
  def go(path):
   print('rota',path,flush=True)
   page.evaluate('(p)=>{location.hash=p;render()}',path);page.wait_for_timeout(50);page.wait_for_selector('main');assert page.locator('h1').count()==1,path
  def act(a):page.locator('[data-action="'+a+'"]').first.click()
  def fill(name,value):page.locator('dialog [name="'+name+'"]').fill(value)
  def submit():page.locator('dialog form button[type="submit"], dialog form button:not([type])').first.click()
  for r in ['inicio','historia','categorias','categorias/vsss','categorias/sim2d','competicoes','projetos','educarino','cursos','curso/intro/0','parcerias','contato','fontes','privacidade','entrar']:go(r)
  go('competicoes');page.locator('#result-year').select_option('2026');assert page.locator('#results-body tr').count()==10;page.locator('#result-category').select_option('sim2d');assert page.locator('#results-body tr').count()==3;go('categorias/sim2d');assert 'Pimentão Verde' in page.locator('main').inner_text();go('sim2d/resultados');assert page.locator('tbody tr').count()==19
  
  for tab in ['inicio','historia','resultados','instalacao','primeiros-passos','arquitetura','codigo','taticas','experimentos','problemas','referencias']:go('sim2d/'+tab)
  go('sim2d/codigo');assert '984 arquivos' in page.locator('#pv-count').inner_text();page.locator('#pv-search').fill('src/strategy.cpp');assert page.locator('tbody tr').count()==1;assert 'Conteúdo consultado' in page.locator('tbody').inner_text();page.locator('#pv-search').fill('');page.locator('#pv-scope').select_option('src/');assert '378 arquivos' in page.locator('#pv-count').inner_text();page.locator('#pv-next').click();assert 'página 2' in page.locator('#pv-count').inner_text();page.locator('#pv-scope').select_option('');page.locator('#pv-evidence').select_option('Conteúdo consultado');assert '44 arquivos' in page.locator('#pv-count').inner_text();page.screenshot(path='/mnt/data/rinobot-v5-codigo.png',full_page=False)
  go('sim2d/inicio');page.screenshot(path='/mnt/data/rinobot-v5-simulation2d.png',full_page=False)
  go('sim2d/resultados');page.screenshot(path='/mnt/data/rinobot-v5-resultados.png',full_page=False)
  go('sim2d/instalacao');page.screenshot(path='/mnt/data/rinobot-v5-instalacao.png',full_page=False)
  go('inicio');page.screenshot(path='/mnt/data/rinobot-v5-home.png',full_page=True)
  go('entrar');act('demo:membro');page.wait_for_url('**#app');page.wait_for_timeout(120);go('app/projetos/P-LIN');assert 'escopo' in page.locator('main').inner_text();go('app/projetos/P-VSS');assert page.locator('.task').count()==4;act('task:VSS-2');page.locator('dialog [name=status]').select_option('Concluído');submit();assert not page.locator('dialog').is_visible();go('app/membros');assert 'restrito' in page.locator('main').inner_text().lower();go('curso/vsss/0');act('complete:vsss:0');assert 'Concluído' in page.locator('main').inner_text();go('curso/line/0');assert 'restrito' in page.locator('main').inner_text().lower()
  go('entrar');act('demo:gerente');page.wait_for_url('**#app');page.wait_for_timeout(120);go('app/projetos/P-VSS/sprints');act('sprint-close:S1');assert 'tarefas' in page.locator('#toast').inner_text();act('sprint-new:P-VSS');fill('name','Sprint teste');fill('goal','Validar fluxo');fill('start','2026-12-07');fill('end','2026-12-14');fill('meetingDate','2026-12-08');submit();assert 'Sprint teste' in page.locator('main').inner_text();state=page.evaluate('JSON.parse(localStorage.getItem("rinobot-demo-v1"))');sid=next(s['id'] for s in state['sprints'] if s['name']=='Sprint teste');mid=next(m['id'] for m in state['meetings'] if m['sprint']==sid);act('sprint-close:'+sid);assert 'ata' in page.locator('#toast').inner_text();act('meeting:'+mid);fill('attendees','Equipe Demo');fill('discussion','Discutimos testes.');fill('decisions','Validar fluxo.');fill('actions','Alex: testar.');submit();act('meeting:'+mid);act('minutes-generate:'+mid);assert 'Ata gerada' in page.locator('dialog').inner_text();act('close');page.on('dialog',lambda d:d.accept());act('sprint-close:'+sid);assert 'Sprint encerrada' in page.locator('#toast').inner_text();go('app/membros');assert 'Bruno Demo' not in page.locator('main').inner_text();act('invite-new');fill('email','novo@example.test');submit();code=page.locator('dialog pre').inner_text();act('close');go('entrar');act('invite-use');fill('code',code);fill('name','Novo Demo');fill('password','test1234');submit();page.wait_for_url('**#app');page.wait_for_timeout(120);assert 'Novo' in page.locator('main').inner_text()
  go('entrar');act('demo:diretor');page.wait_for_url('**#app');page.wait_for_timeout(120);go('app/membros');assert 'Bruno Demo' in page.locator('main').inner_text();act('toggle-user:membro');go('entrar');act('demo:membro');assert 'inativa' in page.locator('#toast').inner_text();act('demo:diretor');go('app/projetos/P-VSS');page.evaluate("document.querySelector('#toast').classList.remove('show')");page.screenshot(path='/mnt/data/rinobot-v5-workspace.png',full_page=True);go('app/relatorios');go('app/auditoria');go('app/solicitacoes');go('educarino');f=page.locator('form[data-form=request]');
  for k,v in [('name','Escola Demo'),('email','escola@example.test'),('org','Escola de Teste'),('topic','9º ano'),('count','30'),('message','Oficina piloto')]:f.locator('[name='+k+']').fill(v)
  f.locator('button').click();assert 'Nenhuma mensagem foi enviada' in page.locator('dialog').inner_text();act('close');go('app/solicitacoes');assert 'Escola de Teste' in page.locator('main').inner_text();page.evaluate('db=JSON.parse(localStorage.getItem(KEY));render()');assert 'Escola de Teste' in page.locator('main').inner_text()
  for role in ['aluno','coordenador','diretor']:
   go('entrar');act('demo:'+role);page.wait_for_url('**#app');page.wait_for_timeout(120);go('app/perfil');go('app/aprendizado')
   if role!='aluno':
    for r in ['app/categoria','app/projetos','app/tarefas','app/reunioes','app/membros','app/relatorios','app/solicitacoes','app/auditoria']:go(r)
  go('entrar');act('demo:sim-demo');page.wait_for_url('**#app');go('app/categoria');assert 'Central técnica' in page.locator('main').inner_text();go('curso/sim2d/0');assert page.locator('.lessonlink').count()==12;act('complete:sim2d:0');assert 'Concluído' in page.locator('main').inner_text();go('curso/sim2d/11');assert 'Entrega e manutenção' in page.locator('main').inner_text();go('app/projetos/P-SIM');assert 'Pimentão Verde' in page.locator('main').inner_text();print('OK V4: 11 páginas técnicas, 984 arquivos indexados, filtros, 19 jogos e curso de 12 módulos com conta Simulation 2D.')
  # New modules: member submits, manager reviews, scope enforced, inventory returned.
  go('entrar');act('demo:membro2');page.wait_for_url('**#app');go('app/conhecimento');assert 'Registro de testes (exemplo)' not in page.locator('main').inner_text()
  go('app/horas');act('v3-hour-new');fill('amount','2');fill('activity','Teste de sensores');submit();assert 'Pendente' in page.locator('main').inner_text()
  go('app/inventario');act('v3-loan-new:I1');fill('qty','2');fill('reason','Teste local');submit();assert 'Pendente' in page.locator('main').inner_text()
  go('app/movimentacoes');act('v3-move-new');fill('reason','Solicitação de teste');submit();assert 'Pendente' in page.locator('main').inner_text()
  go('entrar');act('demo:diretor');page.wait_for_url('**#app');go('app/horas');state=page.evaluate('db');hid=state['hours'][0]['id'];act('v3-hour:'+hid);submit();assert 'Aprovado' in page.locator('main').inner_text()
  go('app/inventario');lid=page.evaluate('db.loans[0].id');act('v3-loan:'+lid);submit();assert '2 de 4 disponíveis' in page.locator('main').inner_text();act('v3-loan:'+lid);submit();assert '4 de 4 disponíveis' in page.locator('main').inner_text()
  go('app/movimentacoes');mid=page.evaluate('db.movements[0].id');act('v3-move:'+mid);fill('note','Análise de demonstração');submit();assert 'Aprovado' in page.locator('main').inner_text()
  go('app/conhecimento');act('v3-knowledge-new');fill('title','POP Demo');fill('body','Passos de teste');submit();assert 'POP Demo' in page.locator('main').inner_text();go('app/organizacao');assert 'Capitania Geral' in page.locator('main').inner_text();page.screenshot(path='/mnt/data/rinobot-v5-organizacao.png',full_page=True)
  go('app/inventario');page.screenshot(path='/mnt/data/rinobot-v5-inventario.png',full_page=True)
  go('entrar');act('demo:aluno');page.wait_for_url('**#app');go('app/inventario');assert 'restrito' in page.locator('main').inner_text().lower()
  print('OK V3: escopo de conhecimento, horas e validação, empréstimo e devolução, solicitação e análise, POP e bloqueio de aluno.')
  mobile=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);mobile.set_default_timeout(5000);load(mobile);mobile.wait_for_selector('main');mobile.locator('[data-action=menu]').click();assert mobile.locator('.navlinks').is_visible();mobile.locator('[data-action=menu]').click();mobile.screenshot(path='/mnt/data/rinobot-v5-mobile.png',full_page=True);assert mobile.evaluate('document.documentElement.scrollWidth <= innerWidth+1');mobile.evaluate("location.hash='sim2d/codigo';render()");mobile.wait_for_timeout(100);assert mobile.evaluate('document.documentElement.scrollWidth <= innerWidth+1');mobile.screenshot(path='/mnt/data/rinobot-v5-sim-mobile.png',full_page=False)
  assert not errors,errors
  print('OK: navegação pública, filtros, rotas privadas, permissões, Kanban, curso, sprint, reunião, ata, convite, revogação, formulário, persistência e menu mobile. Nenhum erro JS.')
  browser.close()
finally:pass
