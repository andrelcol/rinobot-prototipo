# RinoBot Team — portal e workspace

Protótipo **não oficial**, para avaliação. HTML/CSS/JavaScript sem dependências de execução; navegação por hash, inclusive em subpastas do GitHub Pages. Não necessita de Node, compilação, banco ou credenciais externas. Pesquisa pública feita em 07/12/2026.

## Publicar no GitHub Pages

1. Extraia o ZIP. Crie um repositório no GitHub (por exemplo `rinobot-prototipo`).
2. Envie **o conteúdo** da pasta do projeto para a raiz do repositório, incluindo `index.html`, `style.css`, `app.js`, `data.js`, `assets/` e `.nojekyll`.
3. Em **Settings → Pages → Build and deployment**, escolha **Deploy from a branch**, branch `main`, pasta `/ (root)`, e salve.
4. Após a publicação pelo GitHub, o endereço será `https://SEU-USUARIO.github.io/rinobot-prototipo/` (ajuste usuário e repositório). Não é necessário configurar redirecionamento.

Para executar localmente: abra `index.html` ou, preferencialmente, rode `python3 -m http.server 8000` na raiz e acesse `http://localhost:8000`. O navegador pode restringir armazenamento em `file://`. A versão HTML única distribuída separadamente também é navegável; não é necessária no repositório.

## Avaliação guiada

Em **Área de membros**, escolha um perfil de teste com um clique. Todos os perfis iniciais usam senha `demo1234` se preferir login por e-mail. Não use senhas reais. Os endereços abaixo são fictícios, sem caixa postal.

| Perfil | E-mail | Escopo |
| --- | --- | --- |
| Aluno | aluno@demo.rinobot | Cursos públicos, progresso e perfil |
| Membro | membro@demo.rinobot | VSSS, materiais, tarefas atribuídas, comentários e reuniões |
| Gerente | gerente@demo.rinobot | VSSS, projetos, tarefas, sprints, atas, membros e convites da categoria |
| Coordenador | coordenador@demo.rinobot | Todas as categorias, gestão de níveis inferiores, indicadores e solicitações |
| Diretor | diretor@demo.rinobot | Gestão global, papéis inferiores, auditoria e indicadores |

1. Visitante: conheça categorias, filtre o histórico por ano, exporte CSV e abra fontes.
2. Escola ou parceiro: registre uma solicitação fictícia no EducaRino/Parcerias; o registro aparecerá no painel do coordenador/diretor **no mesmo navegador**. O botão de e-mail apenas abre o cliente local, sem enviar nada automaticamente.
3. Aluno: entre em um curso aberto, registre uma resposta, marque módulo concluído e acompanhe o progresso.
4. Membro: abra a trilha VSSS, o quadro do projeto e uma tarefa atribuída a Alex Demo. Mude o status ou arraste um cartão. Outra categoria não deve estar acessível pela UI.
5. Gerente: crie um projeto ou sprint, informando uma reunião dentro do período. A reunião é criada junto com a sprint. Registre participantes, discussão, decisões e encaminhamentos; salve e gere a ata em texto. A ata só reflete o que foi preenchido. Para encerrar a sprint, todas as reuniões devem possuir ata e as tarefas precisam estar concluídas ou ter sido realocadas.
6. Diretor: consulte pessoas, mude papel/categoria de um subordinado, revogue e reative acesso; consulte auditoria. Convide um membro por código local com validade de sete dias. Ative em `Usar convite` na tela de login. Use um e-mail fictício único. O código só funciona na mesma origem/navegador.
7. Restaure a demonstração em **Portal público → Privacidade → Limpar dados do protótipo**.

## Pesquisa, design e conteúdo

- Paleta proposta: vermelho `#e31c35`, preto `#111218`, branco e cinzas. Base visual: bandeira e uniformes em imagens do Critt/UFJF, especialmente Copa Pinhão 2023. A marca SVG é uma interpretação provisória, não o logotipo oficial.
- Seis categorias competitivas segundo TDP RinoBot–Jaguar de 2025, mais Simulation 2D conforme resultados 2026, Gestão e EducaRino. SPL foi integrada à HSL em 2025; validar estrutura atual com a direção.
- 53 registros de eventos/resultados/inscrições/anúncios entre 2017 e 2026; não são 53 competições distintas. O histórico não é exaustivo. Fontes conflitantes nas LARC 2017 e 2018 estão sinalizadas. As qualificações da RoboCup de 2024/2025 não são participações efetivas. O resultado 2023 é atribuído à notícia UFJF. Os links estão em `data.js` e na página Fontes.
- Os cursos são conteúdo introdutório original de demonstração (11 cursos, 33 módulos), não material interno oficial. Robôs e eventos públicos não representam necessariamente o acervo ativo. Pessoas, projetos internos, tarefas, sprints e atas iniciais são fictícios.
- Fotografias institucionais estão referenciadas por URLs de origem com crédito. O ambiente de construção não permitiu baixar os arquivos; há ilustração provisória caso a imagem não carregue. Antes de publicação oficial, confirmar licenças e substituir o símbolo provisório pela marca aprovada.

## Limites importantes e caminho para produção

O GitHub Pages serve arquivos públicos: **não há autenticação, autorização, segregação de dados ou auditoria real**. A aplicação simula regras de papéis e guarda o estado em `localStorage`; qualquer pessoa pode inspecionar ou alterar o código, inclusive os materiais restritos. Não use dados de membros reais, documentos confidenciais ou informações de crianças. O banco não sincroniza entre navegadores ou dispositivos. Os convites são locais e não há envio de e-mails. A ata é montada por template, não por IA ou gravação de áudio. Os cursos têm progresso e exercícios, mas não um LMS completo com avaliações certificadas. Não há upload de arquivos nem editor de cursos/CMS. A publicação neste repositório ainda deve ser realizada pelo avaliador.

Para produção, uma alternativa compatível com GitHub Pages é manter o frontend estático e usar Supabase Auth + PostgreSQL com RLS, funções de autorização/auditoria no servidor, armazenamento privado para materiais, convites enviados por e-mail, controle de versão e backups. Validar o modelo de permissões e requisitos LGPD com a direção antes de migrar dados reais. A lista de cursos e o acervo devem ser revisados pelos responsáveis.

## Teste executado

`node --check app.js` e `node --check data.js` passaram. `tests/smoke.py` usa Chromium/Playwright e um harness DOM em memória, pois a política do navegador no ambiente de construção bloqueia navegação HTTP e file://. O armazenamento local foi simulado, e as imagens externas não foram verificadas. Foram exercitados os fluxos públicos, filtros, restrição de categoria, alteração de status, progresso, criação de sprint e reunião obrigatória, geração de ata, encerramento bloqueado, convite, revogação, solicitação, reconstrução do estado e menu responsivo. Não equivale a teste de implantação no GitHub Pages ou de segurança. Para executar: `pip install playwright`, disponibilize Chromium em `/usr/bin/chromium` e rode `python tests/smoke.py` (ajuste o caminho se necessário).

## Atualização 2 — acervo e Simulation 2D

Inclui uma categoria independente Simulation 2D, curso introdutório de três módulos, projeto/sprint/reunião/tarefa de demonstração, resultados por categoria, painel de conquistas e filtro por categoria. Fonte institucional de 2021 resumida localmente, sem redistribuir o PDF privado. IRONCup 2026 e RCX 2026 confirmadas nos resultados RoboCore; Incheon 2026 é participação informada, com classificação a validar. A divergência LARC 2017 não é computada como pódio. O total histórico ainda não é exaustivo. Para ver os novos exemplos internos em navegador com dados da versão anterior, use o reset de demonstração (apaga alterações locais) ou crie o projeto e o membro manualmente. Não foram importados dados privados da equipe.

## Atualização 3 — estrutura institucional e operação

- Carta institucional 2025: RSM 2023 (dois bronzes), IRONCup 2024 (bronze), divergência LARC 2018 explicitada e removida da contagem de pódios confirmados. A linha RIW da carta não informa ano e conflita com a distribuição de categorias em fontes anteriores; não foi somada.
- Organização: Capitania, Diretorias de Projetos e Gestão, Planejamento e Financeiro, Gestão de Pessoas, Marketing e Educação, conforme documentação consultada. Perfis de autorização permanecem simplificados (coordenador global); o modelo de produção precisa de validação.
- Conhecimento e POPs: registrar, consultar e editar conteúdo fictício por escopo. Horas: registrar, validar por outro responsável e acompanhar referência semanal de seis horas (regimento 2025). Certificados: solicitar análise, sem emitir documento oficial.
- Inventário: cadastrar item, solicitar quantidade e devolução prevista, aprovar por outro perfil, impedir aprovação acima do saldo e registrar devolução. Solicitações internas: afastamento, retorno, mudança de categoria, colaboração, certificado; aprovação não altera automaticamente a situação do membro.
- Atas: campos de redator, responsável, local, horário, duração e observações, inspirados na estrutura do modelo institucional; preenchimento e geração de texto locais.
- As referências institucionais foram resumidas. Nenhum documento privado, dado real de membros, planilha financeira ou inventário real foi incluído. Notion pendente de autorização. Sem autenticação real, o GitHub Pages não protege conteúdo.
- Testes: `python tests/smoke.py` (Playwright, Chromium instalado); cobre regressão V2 e novos fluxos. Harness em memória, não teste de implantação pública.


## V4 — Central técnica Simulation 2D
- Rotas `#sim2d/inicio`, `historia`, `resultados`, `instalacao`, `primeiros-passos`, `arquitetura`, `codigo`, `taticas`, `experimentos`, `problemas`, `referencias` (com prefixo `#sim2d/`).
- Índice offline de 984 arquivos versionados no commit `86afe15be49caf22846e6a80163ce39c921d6925` de `andrelcol/Pimentao_Verde`; 44 com conteúdo consultado e demais identificados estruturalmente. O código-fonte original não é redistribuído.
- 19 partidas de Incheon extraídas dos nomes dos logs oficiais; posição final não confirmada.
- Conta da categoria: `sim2d@demo.rinobot`, senha `demo1234`; perfil de demonstração. Curso expandido com 12 módulos.
- Guia de instalação baseado nos READMEs e scripts; a compilação C++ e os comandos do simulador não foram executados nesta revisão.
- Notion pendente. Nenhum documento interno novo foi copiado para o portal.

## V5 — Biblioteca de materiais e acervo de equipes Simulation 2D

- Todas as nove categorias/frentes oferecem referências públicas e um guia local de integração (Markdown).
- A área interna `#app/materiais/<categoria>` permite que o gerente responsável cadastre, edite e remova links HTTP/HTTPS e anexos de demonstração. Membros consultam somente sua categoria; coordenadores/diretores conforme escopo existente. O limite por anexo é 512 KB, com até 2 MB de anexos no navegador. Não é armazenamento seguro nem compartilhado.
- A opção **Importar referências** aceita um JSON local contendo uma lista de objetos `{cat,title,kind,url,desc}`. Gerentes importam apenas a própria categoria; perfis globais podem importar todas as autorizadas. Não há compartilhamento automático de permissões do Drive. O JSON de referências internas, quando fornecido separadamente, não deve ser enviado ao repositório público.
- `#sim2d/binarios`: 192 entradas — 143 pacotes individuais com nomes e caminhos listados no arquivo histórico oficial, 44 pastas de edições/fases, 5 arquivos coletivos de 2026. Busca, ano, tipo, paginação e CSV em `assets/binarios-simulation2d.csv`.
- Fontes: https://archive.robocup.info/Soccer/Simulation/2D/binaries/RoboCup/ ; https://www.rcss.dev/rc24/rc24-logsbins ; https://www.rcss.dev/rc25/rc25-logsbins ; https://github.com/rcsoccersim/RoboCup2026/releases/tag/RoboCup2026 . Para o acervo 2026, a licença declarada é CC BY-NC 4.0; demais acervos: ver termos da fonte. Pastas são referências, não contagens de executáveis individuais; alguns anos e fases não possuem indexação individual. Não há re-hospedagem dos binários, nem teste de download ou execução. Use ambiente isolado para executáveis de terceiros.
- Testes: `python tests/materials.py` (Playwright/Chromium, harness em memória), além de `python tests/smoke.py` para regressão.
# rinobot-prototipo
# rinobot-prototipo
# rinobot-prototipo
# rinobot-prototipo
# rinobot-prototipo
# rinobot-prototipo
