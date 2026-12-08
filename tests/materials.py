from pathlib import Path
from playwright.sync_api import sync_playwright
import csv,base64
root=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.evaluate("""() => {const store={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>store[k]??null,setItem:(k,v)=>store[k]=String(v),removeItem:k=>delete store[k]}})}""")
 p.set_content('<meta name="viewport" content="width=device-width, initial-scale=1"><div id="app"></div><dialog id="modal"></dialog><div id="toast"></div>');p.add_style_tag(content=(root/'style.css').read_text())
 for f in ['data.js','pv-index.js','sim2d.js','binary-data.js','materials.js','app.js']:p.add_script_tag(content=(root/f).read_text())
 def go(path):p.evaluate('(x)=>{location.hash=x;render()}',path);p.wait_for_timeout(80);assert p.locator('main h1').count()==1
 def act(a):p.locator('[data-action="'+a+'"]').first.click()
 def login(role):go('entrar');act('demo:'+role);p.wait_for_url('**#app');p.wait_for_timeout(100)
 for c in ['vsss','line','lego','mini','spl','combat','sim2d','educa','gestao']:
  go('categorias/'+c+('/materiais' if c!='sim2d' else ''));go('sim2d/materiais' if c=='sim2d' else 'categorias/'+c);assert p.locator('#mat-list .mat-card').count()>=3,c
  assert p.locator('#mat-list [download]').count()==1,c
  assert (root/'assets/materiais'/f'{c}.md').exists()
 print('OK: 9 bibliotecas públicas com arquivos locais e referências externas.')
 go('sim2d/binarios');assert '192 registros' in p.locator('#bin-count').inner_text();p.locator('#bin-year').select_option('2026');assert p.locator('#bin-list tr').count()==5;p.locator('#bin-kind').select_option('Equipe');assert '0 registros' in p.locator('#bin-count').inner_text();p.locator('#bin-year').select_option('');p.locator('#bin-search').fill('HELIOS');assert '9 registros' in p.locator('#bin-count').inner_text();p.locator('#bin-search').fill('');assert '143 registros' in p.locator('#bin-count').inner_text();p.locator('#bin-next').click();assert 'página 2' in p.locator('#bin-count').inner_text();p.locator('#bin-kind').select_option('');p.screenshot(path='/mnt/data/rinobot-v5-binarios.png');print('OK: 192 registros, busca por equipe, filtro de ano e tipo e paginação.')
 login('gerente');go('app/materiais/vsss');act('mat-import:vsss');p.locator('dialog [name=bundle]').set_input_files({'name':'refs.json','mimeType':'application/json','buffer':b'[{"cat":"vsss","title":"Importado","url":"https://example.com/curso"},{"cat":"line","title":"Fora de escopo","url":"https://example.com/outro"}]'});p.locator('dialog form button').click();p.wait_for_timeout(200);assert p.get_by_text('Importado',exact=True).count()==1;assert not any(x['cat']=='line' for x in p.evaluate('matRead()'));print('OK: importação JSON restrita à categoria autorizada.');act('mat-new:vsss');p.locator('dialog [name=title]').fill('Link Drive de teste');p.locator('dialog [name=url]').fill('https://drive.google.com/drive/folders/example');p.locator('dialog form button').click();p.wait_for_timeout(100);assert p.get_by_text('Link Drive de teste',exact=True).count()==1
 act('mat-new:vsss');p.locator('dialog [name=title]').fill('Arquivo de teste');p.locator('dialog [name=attachment]').set_input_files({'name':'teste.txt','mimeType':'text/plain','buffer':b'Rinobot teste'});p.locator('dialog form button').click();p.wait_for_timeout(200);assert p.get_by_text('Arquivo de teste',exact=True).count()==1
 data=p.evaluate('matRead()');fid=next(x['id'] for x in data if x['title']=='Arquivo de teste');lid=next(x['id'] for x in data if x['title']=='Link Drive de teste');assert base64.b64decode(next(x['file']['base64'] for x in data if x['id']==fid))==b'Rinobot teste'
 with p.expect_download() as d:act('mat-download:'+fid)
 assert d.value.suggested_filename=='teste.txt';assert d.value.path().read_bytes()==b'Rinobot teste'
 act('mat-edit:'+lid);p.locator('dialog [name=title]').fill('Link atualizado');p.locator('dialog form button').click();p.wait_for_timeout(100);assert p.get_by_text('Link atualizado',exact=True).count()==1
 go('app/materiais/vsss');p.screenshot(path='/mnt/data/rinobot-v5-materiais.png');p.locator('#mat-search').fill('Link atualizado');assert p.locator('.mat-card:visible').count()==1
 login('membro');go('app/materiais/vsss');assert p.get_by_text('Arquivo de teste',exact=True).count()==1;assert p.locator('[data-action^="mat-new"]').count()==0
 go('app/materiais/line');assert 'restrito' in p.locator('main h1').inner_text().lower();login('membro2');go('app/materiais/vsss');assert 'restrito' in p.locator('main h1').inner_text().lower();go('categorias/vsss');assert p.get_by_text('Arquivo de teste',exact=True).count()==0
 login('diretor');go('app/materiais/vsss');p.on('dialog',lambda d:d.accept());act('mat-delete:'+fid);assert not p.evaluate('matRead()').__str__().count('Arquivo de teste');print('OK: cadastro de link, anexo, download íntegro, edição, remoção, persistência e escopo de acesso.')
 p.set_viewport_size({'width':390,'height':844});go('sim2d/binarios');assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+2');p.screenshot(path='/mnt/data/rinobot-v5-binarios-mobile.png');print('OK: responsividade mobile e sem overflow de página.')
 assert not errors,errors
 print('OK: sem erros JS. Harness em memória, sem testes de download dos binários externos.')
 b.close()
