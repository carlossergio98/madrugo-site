# Gera o blog do MadruGO (blog/index.html e blog/<slug>/index.html) a partir dos posts abaixo.
# Para publicar um post novo: acrescente um item em POSTS (o mais novo primeiro) e rode:  python3 tools/blog.py
import html, os, re

SITE = 'https://madrugo.com.br'
RAIZ = os.path.join(os.path.dirname(__file__), '..')

POSTS = [
 {
  'slug': 'natal-fraco-bras-25-de-marco-2026',
  'data': '2026-12-11',
  'tag': 'Notícias do Brás',
  'titulo': 'Natal mais fraco no Brás e na 25: o que fazer com a mercadoria parada',
  'resumo': 'Lojista reclama de rua vazia e de estoque encalhado em dezembro. Mas tem quem esteja vendendo, e o atacado está segurando melhor que o varejo.',
  'ligeiro': ['Muito cliente agora pesquisa e compra pelo celular, antes de pisar na rua.',
              'No Brás, tem fabricante com mais da metade das peças paradas em pleno dezembro.',
              'Quem vende no atacado, para revendedor, está sentindo menos que o varejo.'],
  'corpo': """
<p>Quem passou pela 25 de Março nesta semana viu: em dezembro a rua costuma lotar, e este ano está mais vazia. Uma reportagem de 9 de dezembro contou que o movimento, que nessa época chega perto de 1 milhão de pessoas por dia, caiu para algo em torno de 180 mil. O motivo mais citado é o celular. O cliente pesquisa preço no telefone, às vezes dentro da própria loja, e muita gente prefere pedir online para fugir da muvuca.</p>
<p>No Brás o relato é parecido. Um atacadista de roupas contou à Folha que no começo de dezembro do ano passado já tinha vendido quase tudo. Este ano, mais da metade das peças continua na prateleira. Ele também não conseguiu subir o preço para cobrir tecido e aluguel mais caros, e resumiu assim: antes sobrava um pouco de lucro, agora é só para se manter.</p>
<h2>Por que está assim</h2>
<p>A associação dos lojistas do Brás (Alobrás) aponta as bets: muita família se enrolou em dívida e está usando o 13º para pagar conta, não para comprar presente. A FecomercioSP calcula que o varejo da cidade de São Paulo deve fechar 2026 com queda de 10,3%.</p>
<p>Tem também a briga com as plataformas de fora. Para a Alobrás, o fim da "taxa das blusinhas" deixou os sites estrangeiros pagando proporcionalmente menos imposto que quem produz aqui.</p>
<h2>Nem tudo está parado</h2>
<p>A Univinco, que reúne os lojistas da 25, ainda espera fechar o fim de ano até 8% acima de 2025, com as vendas reagindo depois do Halloween. Um gerente de loja de brinquedos do Brás disse que o atacado está indo melhor que o varejo, e uma confeccionista contou que o caixa melhorou com a procura por peça vermelha. Quem tem o que o cliente quer agora, e chega até ele, está vendendo.</p>
<h2>O que dá pra fazer nesta reta final</h2>
<ol><li><b>Vá atrás do revendedor, não espere ele vir.</b> Mande foto e preço no WhatsApp para quem já comprou de você. O cliente que pesquisa no celular é o mesmo que responde mensagem.</li>
<li><b>Desconto para quem leva volume.</b> Peça parada custa aluguel. Melhor girar com margem menor do que chegar em fevereiro com o estoque cheio.</li>
<li><b>Cuidado com o fiado.</b> Com o cliente endividado, vender a prazo é arriscado. Venda, mas anote tudo e cobre na data.</li>
<li><b>Olhe quanto está sobrando de verdade.</b> Tecido e aluguel subiram. Se o preço não acompanhou, é bom saber o tamanho do aperto antes de comprar mais matéria-prima para janeiro.</li></ol>
<div class="caixa-madrugo"><b>No MadruGO</b><p>Fechou com um revendedor pelo WhatsApp? Mande pro robô <code>vendi 2 fardos pro Wilson, metade agora e o resto em 15 dias</code>. Ele faz o recibo com a sua marca e te lembra de quem está atrasado. No fim do mês, pergunte <code>quanto sobrou esse mês?</code> para ver o que entrou, o que saiu com tecido e aluguel, e o que ficou no bolso.</p></div>
""",
  'fontes': [('Encontra 25 de Março: compras online mudam movimento na 25 (10/12/2026)', 'https://www.encontra25demarco.com.br/compras-online-mudam-movimento-na-25-de-marco/'),
             ('Folha de S.Paulo (C-level): varejo chega ao Natal pressionado por endividamento (10/12/2026)', 'https://khanlist.com/story/varejo-chega-ao-natal-pressionado-por-endividamento-b049b229')],
 },
 {
  'slug': 'teto-do-mei-110-mil-2027',
  'data': '2026-12-11',
  'tag': 'MEI',
  'titulo': 'Teto do MEI sobe para R$ 110 mil em 2027 (e dívidas podem ser perdoadas)',
  'resumo': 'A lei já foi sancionada: quem fatura entre R$ 81 mil e R$ 110 mil por ano pode continuar MEI em 2027. Veja o que muda e o que fazer para não perder o perdão das dívidas.',
  'ligeiro': ['Limite anual do MEI: <b>R$ 110 mil em 2027</b> e <b>R$ 140 mil em 2028</b> (hoje é R$ 81 mil).',
              'O MEI vai poder ter <b>até 2 empregados</b> (hoje é 1).',
              'Dívidas do MEI com a União podem ser perdoadas, mas só para quem pagar o DAS em dia nos meses seguintes.'],
  'corpo': '''
<p>O presidente sancionou em 21 de outubro de 2026 a <b>Lei Complementar nº 238/2026</b> (o antigo PLP 186/2026), do programa Prospera MEI. Ela mexe em três coisas que interessam direto a quem fabrica e vende no Brás, na 25 de Março e no Pari.</p>
<h2>1. O limite de faturamento sobe em dois degraus</h2>
<p>O teto anual, que está em R$ 81 mil desde 2018, passa para <b>R$ 110 mil a partir de 1º de janeiro de 2027</b> e para <b>R$ 140 mil a partir de 1º de janeiro de 2028</b>. R$ 110 mil por ano dá, em média, <b>R$ 9.166 por mês</b>.</p>
<p>Na prática: quem hoje vende entre R$ 81 mil e R$ 110 mil por ano e estava com medo de virar microempresa pode continuar MEI em 2027. <b>Atenção:</b> durante 2026 o limite ainda é R$ 81 mil.</p>
<h2>2. Até dois empregados</h2>
<p>O MEI vai poder contratar até <b>dois</b> empregados, em vez de um. Para fábrica pequena (uma costureira e um ajudante, por exemplo) isso faz diferença.</p>
<h2>3. Perdão das dívidas com a União</h2>
<p>A lei prevê o perdão automático das dívidas do MEI com a União, sem precisar pedir. Mas tem condição: para manter o benefício, é preciso <b>pagar o DAS em dia</b> nos meses seguintes. Quem atrasar pode perder o perdão.</p>
<div class="caixa-madrugo"><b>No MadruGO</b><p>Mande pro robô: <code>DAS de 82,05 vence dia 20 todo mês</code>. Ele te lembra no aviso da manhã e, quando você disser <code>paguei o DAS</code>, lança no caixa e agenda o do mês seguinte. E pergunte <code>quanto entrou esse ano?</code> para acompanhar se você está perto do limite.</p></div>
<h2>O que fazer agora</h2>
<ol><li>Some quanto você vendeu em 2026. Se passou de R$ 81 mil, fale com seu contador antes de janeiro.</li>
<li>Coloque o DAS em dia e não atrase em 2027, para não perder o perdão.</li>
<li>Se pensa em contratar mais alguém, a partir de 2027 o MEI pode ter dois empregados.</li></ol>
''',
  'fontes': [('Planalto — Lula sanciona lei que amplia benefícios para MEIs (21/10/2026)', 'https://www.gov.br/planalto/pt-br/acompanhe-o-planalto/noticias/2026/10/lula-sanciona-lei-que-amplia-beneficios-para-meis-e-envia-ao-congresso-pec-sobre-tarifa-zero-no-transporte-coletivo'),
             ('Ministério do Empreendedorismo — Sancionada lei que amplia medidas para MEIs', 'https://www.gov.br/memp/pt-br/assuntos/noticias/lula-sanciona-lei-que-amplia-beneficios-para-meis-e-envia-ao-congresso-pec-sobre-tarifa-zero-no-transporte-coletivo')],
 },
 {
  'slug': 'nota-fiscal-mei-2027',
  'data': '2026-12-11',
  'tag': 'Nota fiscal',
  'titulo': 'Nota fiscal do MEI em 2027: o que muda de verdade',
  'resumo': 'A partir de janeiro, o MEI precisa de documento fiscal em toda venda. Para cliente pessoa física existe uma saída; para lojista com CNPJ, a nota continua obrigatória.',
  'ligeiro': ['Vendeu para <b>empresa (CNPJ)</b>? Nota fiscal <b>obrigatória</b>, hoje e em 2027.',
              'Vendeu para <b>pessoa física sem CNPJ</b>? Em 2027 a declaração anual do MEI (DASN-Simei) pode valer como documento fiscal, ou dá para emitir uma nota única no fim do mês.',
              'Para emitir nota de produto você precisa de <b>certificado digital</b> e <b>Inscrição Estadual</b>.'],
  'corpo': '''
<h2>Como é hoje (até 31/12/2026)</h2>
<p>O MEI é obrigado a emitir nota quando vende para <b>outra empresa</b> (quem tem CNPJ). Para pessoa física (consumidor final), a nota só é necessária se o cliente pedir.</p>
<h2>O que muda em 1º de janeiro de 2027</h2>
<p>Com a Reforma Tributária, a <b>Resolução CGSN nº 190/2026</b> passou a exigir documento fiscal em <b>todas</b> as vendas do MEI, inclusive para pessoa física. Em outubro, a <b>Resolução CGSN nº 195/2026</b> criou uma saída para a venda a consumidor final pessoa física sem CNPJ: a <b>DASN-Simei</b> (a declaração anual que o MEI já entrega) pode ser usada como documento fiscal dessas vendas. Outra opção citada por contadores é emitir uma <b>nota mensal consolidada</b> com as vendas do mês para pessoa física.</p>
<table><tr><th>Para quem você vendeu</th><th>Até 31/12/2026</th><th>A partir de 2027</th></tr>
<tr><td>Loja ou empresa com CNPJ</td><td>Nota obrigatória</td><td>Nota obrigatória (a DASN-Simei não serve)</td></tr>
<tr><td>Pessoa física sem CNPJ</td><td>Nota só se pedir</td><td>Documento fiscal obrigatório: DASN-Simei, nota mensal ou nota por venda</td></tr></table>
<p>As notas também passam a ter os campos dos novos tributos <b>IBS e CBS</b>, da Reforma Tributária.</p>
<h2>No atacado do Brás, isso pesa</h2>
<p>Muita gente que compra no atacado é lojista com CNPJ. Para esse cliente, a nota já é obrigatória e continua sendo. Se você vende para loja e ainda não emite nota, 2027 é a hora de se organizar.</p>
<h2>O que você precisa para emitir nota de produto (NF-e)</h2>
<ul><li><b>Inscrição Estadual</b> na Secretaria da Fazenda do seu estado. Sem ela a nota é recusada.</li>
<li><b>Certificado digital</b> da empresa (e-CNPJ). O modelo A1 costuma custar entre R$ 170 e R$ 600 por ano.</li>
<li>Um emissor: o gratuito do governo (app Nota Fiscal Fácil, em vários estados) ou um sistema pago.</li>
<li>O <b>CNPJ</b> (ou CPF) e o endereço do cliente, e o código fiscal de cada produto (NCM), que seu contador define.</li></ul>
<div class="caixa-madrugo"><b>No MadruGO</b><p>Estamos preparando a emissão de nota pelo próprio WhatsApp: você fala a venda, confirma com SIM e recebe a nota pronta para mandar ao cliente. Enquanto isso, vá cadastrando o CNPJ dos clientes que são lojas.</p></div>
<h2>O que fazer agora</h2>
<ol><li>Separe quais clientes têm CNPJ: para eles, nota sempre.</li>
<li>Confira se você tem Inscrição Estadual e certificado digital.</li>
<li>Pergunte ao seu contador qual caminho usar para as vendas a pessoa física em 2027.</li></ol>
''',
  'fontes': [('NFe+ — Nota fiscal MEI: o que muda em 2027 (Resoluções CGSN 190 e 195/2026)', 'https://blog.nfemais.com.br/como-emitir-nota-fiscal-sendo-mei/'),
             ('Hébert Costa Contador — MEI e nota fiscal em 2027', 'https://hebertcosta-contador.com.br/mei-nota-fiscal-2027/'),
             ('Escritório Dreher — DASN-Simei ou nota mensal', 'https://escritoriodreher.com.br/blog/mei-e-a-nota-para-pessoa-fisica-em-2027-dasn-simei-ou-nota-mensal/'),
             ('Meu Contador Online — Nota fiscal do MEI com IBS e CBS em 2027', 'https://www.meucontadoronline.com.br/blog/nota-fiscal-do-mei-ibs-cbs-2027/')],
 },
 {
  'slug': 'das-mei-2026-valor-vencimento',
  'data': '2026-12-11',
  'tag': 'MEI',
  'titulo': 'DAS do MEI: quanto pagar e quando vence',
  'resumo': 'Em 2026 o DAS de quem fabrica ou vende produto é R$ 82,05 e vence todo dia 20. Em janeiro o valor muda junto com o salário mínimo.',
  'ligeiro': ['Comércio ou indústria: <b>R$ 82,05</b> por mês em 2026.',
              'Vence <b>todo dia 20</b>.',
              'Em 2027 o valor muda com o novo salário mínimo: confira a guia de fevereiro.'],
  'corpo': '''
<p>O DAS é a guia mensal do MEI. Ele junta a contribuição do INSS (5% do salário mínimo) com um valor fixo de imposto: <b>R$ 1 de ICMS</b> para quem vende ou fabrica produto e <b>R$ 5 de ISS</b> para quem presta serviço.</p>
<table><tr><th>Atividade</th><th>DAS em 2026</th></tr>
<tr><td>Comércio ou indústria (estojo, bolsa, roupa, óculos…)</td><td><b>R$ 82,05</b></td></tr>
<tr><td>Serviços</td><td>R$ 86,05</td></tr>
<tr><td>Comércio e serviços</td><td>R$ 87,05</td></tr></table>
<p>Esses valores usam o salário mínimo de 2026 (R$ 1.621). O pagamento vence <b>todo dia 20</b>, referente ao mês anterior. O valor é o mesmo não importa quanto você vendeu no mês, desde que fique dentro do limite do ano.</p>
<h2>E em 2027?</h2>
<p>A parte do INSS acompanha o salário mínimo. Quando o novo salário mínimo de 2027 for publicado, a guia muda. A primeira guia com o valor novo vence em fevereiro, referente a janeiro.</p>
<div class="caixa-madrugo"><b>No MadruGO</b><p>Mande: <code>DAS de 82,05 vence dia 20 todo mês</code>. O robô lembra no aviso da manhã e, no <code>paguei o DAS</code>, lança como <i>Impostos e taxas</i> no seu caixa.</p></div>
<h2>O que fazer agora</h2>
<ol><li>Deixe o DAS em débito automático ou agendado no MadruGO.</li>
<li>Em fevereiro, confira se a guia veio com o valor novo.</li>
<li>Não atrase: em 2027, quem paga em dia mantém o perdão das dívidas da nova lei do MEI.</li></ol>
''',
  'fontes': [('Contábeis — MEI em 2026: valores atualizados do DAS', 'https://www.contabeis.com.br/noticias/74842/mei-em-2026-veja-o-que-muda-no-das-nota-fiscal-e-regras/'),
             ('Brasil Indicadores — DAS-MEI 2026', 'https://brasilindicadores.com.br/das-mei/')],
 },
 {
  'slug': 'reforma-tributaria-cbs-ibs-pequeno-fabricante',
  'data': '2026-12-11',
  'tag': 'Reforma tributária',
  'titulo': 'Reforma tributária: CBS e IBS em palavras simples, para o pequeno fabricante',
  'resumo': 'Cinco impostos viram dois, aos poucos, até 2033. O MEI e o Simples continuam, mas quem vende para empresa grande precisa ficar de olho no tal do crédito.',
  'ligeiro': ['PIS, Cofins, ICMS, ISS e IPI vão sendo trocados por <b>CBS</b> e <b>IBS</b>.',
              'A <b>CBS</b> substitui PIS e Cofins a partir de <b>2027</b>; a troca completa termina em <b>2033</b>.',
              'MEI e Simples continuam. Mas o seu cliente empresa só aproveita como crédito o que você de fato pagou de imposto.'],
  'corpo': '''
<h2>O que é</h2>
<p>A Reforma Tributária troca cinco tributos sobre o consumo (<b>PIS, Cofins, ICMS, ISS e IPI</b>) por dois: a <b>CBS</b> (federal) e o <b>IBS</b> (de estados e municípios). A ideia é simplificar e cobrar o imposto em cada etapa, com crédito do que foi pago antes.</p>
<h2>Quando</h2>
<ul><li><b>2027:</b> a CBS começa a valer no lugar de PIS e Cofins.</li>
<li><b>2027 a 2032:</b> transição gradual, com os impostos antigos diminuindo.</li>
<li><b>2033:</b> ICMS, ISS, PIS e Cofins deixam de existir.</li></ul>
<h2>E o MEI e o Simples?</h2>
<p>Continuam existindo. O MEI segue pagando o valor fixo do DAS, e a CBS e o IBS entram dentro da guia única. Quem é do Simples Nacional (microempresa) pode escolher se recolhe CBS e IBS dentro do Simples ou pelo regime regular, sem mudar o resto da guia.</p>
<h2>Onde mora o perigo: o crédito</h2>
<p>No sistema novo, a loja ou empresa que compra de você abate do imposto dela o que foi pago nas etapas anteriores. Só que, quando o fornecedor é do Simples ou MEI, o cliente <b>só aproveita como crédito o valor que o fornecedor efetivamente pagou</b>, que é menor. Algumas empresas grandes podem começar a pedir desconto ou a preferir fornecedor que gere mais crédito.</p>
<p>Para quem vende para sacoleira e lojinha pequena, isso deve mudar pouco. Para quem vende para rede de lojas, vale conversar com o contador sobre qual regime compensa.</p>
<div class="caixa-madrugo"><b>No MadruGO</b><p>Saber quanto sobra é o primeiro passo para decidir. Pergunte ao robô <code>quanto sobrou esse mês?</code>: ele mostra o que entrou, o que saiu por categoria e o resultado.</p></div>
<h2>O que fazer agora</h2>
<ol><li>Veja quanto das suas vendas vai para empresas grandes e quanto para lojinhas e pessoas.</li>
<li>Se você é do Simples e vende muito para empresa, pergunte ao contador sobre recolher CBS e IBS pelo regime regular.</li>
<li>Comece a emitir nota direitinho: em 2027 ela traz os campos de CBS e IBS.</li></ol>
''',
  'fontes': [('Sebrae — FAQ Reforma Tributária (cronograma e Simples Nacional)', 'https://agenciasebrae.com.br/wp-content/uploads/2026/01/FAQ_Reforma_Tributaria.pdf'),
             ('InvestNews — O que muda em 2027 com a CBS', 'https://investnews.com.br/?p=889785'),
             ('Conta Azul — O que muda com a Reforma Tributária', 'https://contaazul.com/blog/o-que-muda-com-a-reforma-tributaria-na-empresa/')],
 },
]

CSS = open(os.path.join(RAIZ, 'manual', 'index.html'), encoding='utf-8').read().split('<style>')[1].split('</style>')[0]
CSS += '''
.cartoes{display:grid;gap:14px;margin:20px 0}
.cartao{display:block;background:#fff;border:1px solid var(--linha);border-radius:16px;padding:18px 20px;text-decoration:none}
.cartao:hover{border-color:var(--aurora)}
.cartao h2{font-size:1.25rem;margin:6px 0}
.etiqueta{display:inline-block;font:700 .8rem Inter,sans-serif;color:var(--noite);background:#FFE7A8;border-radius:999px;padding:2px 10px}
.data{color:var(--cinza);font-size:.9rem}
.ligeiro{background:var(--noite);color:#fff;border-radius:16px;padding:16px 20px;margin:18px 0}
.ligeiro strong{color:var(--aurora);font-family:Montserrat,sans-serif}
.ligeiro ul{margin:8px 0 0;padding-left:1.2em}.ligeiro li{margin:6px 0}
.caixa-madrugo{background:#fff;border:1px solid var(--linha);border-left:5px solid var(--verde);border-radius:12px;padding:12px 16px;margin:18px 0}
.aviso{color:var(--cinza);font-size:.92rem;border-top:1px solid var(--linha);margin-top:28px;padding-top:12px}
article h2{margin-top:26px}
ol,ul{max-width:68ch}
'''
CSP = "default-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; object-src 'none'; base-uri 'none'; form-action 'self'"
MES = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']
def data_br(d): a, m, dd = d.split('-'); return f'{int(dd)} de {MES[int(m)-1]} de {a}'
def limpo(s): return re.sub('<[^>]+>', '', s)

def pagina(titulo, descricao, canonico, miolo, nivel):
    pre = '../' * nivel
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<link rel="canonical" href="{canonico}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(descricao)}">
<meta property="og:title" content="{html.escape(titulo)}"><meta property="og:description" content="{html.escape(descricao)}"><meta property="og:image" content="{SITE}/assets/compartilhar.jpg">
<meta name="theme-color" content="#0E1A3A">
<link rel="icon" href="{pre}assets/icone-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Montserrat:ital,wght@0,800;1,800&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header>
  <div class="miolo topo"><a href="/" aria-label="MadruGO"><img src="{pre}assets/madrugo-logo-claro.svg" alt="MadruGO" width="185" height="40"></a><a href="/blog/" style="color:#fff;font-weight:700;text-decoration:none">Blog</a></div>
  {miolo[0]}
</header>
<main class="miolo">{miolo[1]}</main>
<footer><div class="miolo">MadruGO · Anota, controla e resolve. · <a href="/">Site</a> · <a href="/manual/">Manual</a> · <a href="/blog/">Blog</a></div></footer>
</body>
</html>
'''

def gerar():
    os.makedirs(os.path.join(RAIZ, 'blog'), exist_ok=True)
    cartoes = ''.join(f'''<a class="cartao" href="/blog/{p['slug']}/"><span class="etiqueta">{p['tag']}</span> <span class="data">{data_br(p['data'])}</span><h2>{html.escape(p['titulo'])}</h2><p>{html.escape(p['resumo'])}</p></a>''' for p in POSTS)
    capa = '<div class="miolo capa"><h1>Fica ligeiro</h1><p>Imposto, nota fiscal, MEI e produção: o que mudou e o que fazer, em português claro, para quem fabrica e vende no Brás, na 25 de Março e no Pari.</p></div>'
    corpo = f'<div class="cartoes">{cartoes}</div><p class="aviso">Os textos explicam regras gerais e citam as fontes. Não substituem o seu contador: cada empresa tem a sua situação.</p>'
    open(os.path.join(RAIZ, 'blog', 'index.html'), 'w', encoding='utf-8').write(pagina('Blog do MadruGO: imposto, nota fiscal e MEI sem enrolação', 'Notícias e guias de imposto, nota fiscal, MEI e produção para fabricantes do Brás, 25 de Março e Pari.', f'{SITE}/blog/', (capa, corpo), 1))
    for p in POSTS:
        capa = f'<div class="miolo capa"><span class="etiqueta">{p["tag"]}</span><h1 style="font-size:clamp(1.7rem,5vw,2.5rem);margin-top:10px">{html.escape(p["titulo"])}</h1><p>{html.escape(p["resumo"])}</p></div>'
        ligeiro = '<div class="ligeiro"><strong>Fica ligeiro</strong><ul>' + ''.join(f'<li>{x}</li>' for x in p['ligeiro']) + '</ul></div>'
        fontes = '<h2>Fontes</h2><ul>' + ''.join(f'<li><a href="{html.escape(u)}" rel="noopener">{html.escape(t)}</a></li>' for t, u in p['fontes']) + '</ul>'
        corpo = f'<article><p class="data">Atualizado em {data_br(p["data"])}</p>{ligeiro}{p["corpo"]}{fontes}<p class="aviso">Este texto explica regras gerais e não substitui o seu contador. Regras e valores podem mudar: confira a data de atualização.</p><p><a href="/blog/">← Todos os posts</a></p></article>'
        d = os.path.join(RAIZ, 'blog', p['slug']); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(pagina(p['titulo'] + ' · MadruGO', limpo(p['resumo']), f'{SITE}/blog/{p["slug"]}/', (capa, corpo), 2))
    # sitemap
    sm = os.path.join(RAIZ, 'sitemap.xml'); s = open(sm, encoding='utf-8').read()
    s = re.sub(r'\s*<url><loc>https://madrugo\.com\.br/blog/[^<]*</loc><lastmod>[^<]*</lastmod></url>', '', s)
    novos = [f'  <url><loc>{SITE}/blog/</loc><lastmod>{POSTS[0]["data"]}</lastmod></url>'] + [f'  <url><loc>{SITE}/blog/{p["slug"]}/</loc><lastmod>{p["data"]}</lastmod></url>' for p in POSTS]
    s = s.replace('</urlset>', '\n'.join(novos) + '\n</urlset>')
    open(sm, 'w', encoding='utf-8').write(re.sub(r'\n{2,}', '\n', s))
    print('blog:', len(POSTS), 'posts')

gerar()
