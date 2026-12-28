# Gera o blog do MadruGO (blog/index.html e blog/<slug>/index.html) a partir dos posts abaixo.
# Para publicar um post novo: acrescente um item em POSTS (o mais novo primeiro) e rode:  python3 tools/blog.py
import html, os, re

SITE = 'https://madrugo.com.br'
RAIZ = os.path.join(os.path.dirname(__file__), '..')

POSTS = [
 {
  'slug': 'reforma-tributaria-adiada-marco-2027',
  'data': '2026-12-28',
  'tag': 'Reforma tributária',
  'titulo': 'Reforma adiada: CBS e IBS só começam a ser cobrados em 1º de março de 2027',
  'resumo': 'O STF aprovou o acordo que passa a cobrança dos impostos novos de janeiro para março. Em janeiro e fevereiro vale tudo como em 2026. Veja o que muda pra quem é MEI ou do Simples.',
  'ligeiro': ['CBS, IBS e Imposto Seletivo começam a ser cobrados em <b>1º de março de 2027</b>, e não mais em janeiro.',
              'Até <b>28 de fevereiro</b> continuam PIS, Cofins, IPI, ICMS e ISS, do jeito que estão hoje.',
              'Quem é do Simples e paga tudo na guia única não precisa mudar nada na nota em janeiro e fevereiro.'],
  'corpo': """
<p>A reforma tributária ganhou dois meses. No dia 21 de dezembro, o ministro Dias Toffoli, do STF, aprovou o acordo entre o governo, o Comitê Gestor do IBS e as confederações do comércio, da indústria e dos serviços. Com isso, a cobrança da CBS, do IBS e do Imposto Seletivo passa de 1º de janeiro para <b>1º de março de 2027</b>.</p>
<p>A decisão já vale. O plenário do Supremo ainda vai confirmar, mas o efeito é imediato. Em nota de 23 de dezembro, a Receita Federal e o Comitê Gestor chamaram a nova data de definitiva e disseram que ela não será adiada de novo.</p>
<h2>O que vale em janeiro e fevereiro</h2>
<p>Até 28 de fevereiro, os impostos são os de sempre: PIS, Cofins, IPI, ICMS e ISS, com as mesmas regras de 2026. A CBS e o IBS só passam a ser pagos de verdade em março.</p>
<table><tr><th>Sua situação</th><th>Janeiro e fevereiro de 2027</th></tr>
<tr><td>MEI, guia fixa todo mês</td><td>A nota oficial não fala do MEI. Não achamos nenhuma mudança na guia por causa do adiamento.</td></tr>
<tr><td>Simples, tudo na guia única</td><td>Segundo a Fazenda, não precisa mudar nada na nota. Emita como hoje.</td></tr>
<tr><td>Simples que escolheu pagar CBS e IBS por fora, ou lucro presumido</td><td>A nota continua com os campos de CBS e IBS, mas é só teste. Não paga nada desses dois até 28/02.</td></tr></table>
<p>Não sabe em qual linha você está? Pergunte ao contador. Quase todo pequeno do Brás está na primeira ou na segunda.</p>
<h2>E o preço do fornecedor?</h2>
<p>O Wang tem um box de bolsas no Brás e compra zíper e couro sintético de dois fornecedores. Se em janeiro algum deles disser que vai subir o preço "por causa da reforma", vale perguntar qual imposto mudou. Pelo acordo, até o fim de fevereiro são os mesmos impostos de 2026. Aumento pode até vir, mas por outro motivo.</p>
<p>O mesmo vale do outro lado do balcão. O lojista que compra de você pode perguntar se a tabela muda em janeiro. A resposta curta: por imposto novo, não antes de março.</p>
<h2>O que o adiamento não muda</h2>
<p>A guia de dezembro do Simples continua vencendo em <b>20 de janeiro</b>. O comunicado não fala do fim do regime de caixa do Simples, que explicamos no post da semana passada. Enquanto não sair nada diferente, conte com aquela regra.</p>
<p>E os dois meses a mais não mudam o destino. Em março a CBS entra no lugar do PIS e da Cofins do mesmo jeito. Quem usar janeiro e fevereiro pra arrumar as contas chega em março sabendo quanto lucra em cada peça.</p>
<div class="caixa-madrugo"><b>No MadruGO</b><p>Aproveite esses dois meses pra saber quanto sobra de verdade. Anote o que gasta: <code>gastei 300 de tecido</code>. No fim do mês, pergunte <code>quanto sobrou esse mês?</code>. E coloque a guia na lista de contas, pra ela aparecer no aviso da manhã: <code>DAS 82 vence dia 20 todo mês</code>. Se quiser levar os números pro contador, peça <code>manda o relatório do mês</code> e o robô manda o PDF.</p></div>
<h2>O que fazer agora</h2>
<ol><li>Pergunte ao contador em qual linha da tabela você está.</li>
<li>Se é MEI ou Simples com guia única, emita nota em janeiro do mesmo jeito que emite hoje.</li>
<li>Separe o dinheiro da guia de dezembro, que vence em <b>20 de janeiro de 2027</b>.</li>
<li>Em fevereiro, sente com o contador e veja se o seu preço precisa mudar a partir de março.</li>
<li>Ouviu falar de aumento "por causa da reforma" em janeiro? Pergunte qual imposto mudou antes de aceitar.</li></ol>
""",
  'fontes': [('Ministério da Fazenda: Receita e Comitê Gestor do IBS sobre o adiamento da reforma (23/12/2026)', 'https://www.gov.br/fazenda/pt-br/canais_atendimento/imprensa/notas-conjuntas/comite-gestor-do-IBS-e-receita-federal-emitem-comunicado-conjunto-sobre-adiamento-da-reforma-tributaria'),
             ('Receita Federal: comunicado conjunto RFB e CGIBS (dezembro de 2026)', 'https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/dezembro/comunicado-conjunto-receita-federal-do-brasil-2013-rfb-e-comite-gestor-do-ibs-2013-cgibs'),
             ('JOTA: Dias Toffoli homologa acordo para que CBS seja cobrada a partir de 1º de março (21/12/2026)', 'https://www.jota.info/coberturas-especiais/pulso-da-reforma/dias-toffoli-homologa-acordo-para-que-cbs-seja-cobrada-a-partir-de-1o-de-marco'),
             ('Lefosse Advogados: STF adia para 1º de março de 2027 a cobrança da CBS, do IBS e do Imposto Seletivo', 'https://lefosse.com/noticias/alerta/stf-homologa-acordo-e-adia-para-1-de-marco-de-2027-o-inicio-da-cobranca-da-cbs-do-ibs-e-do-imposto-seletivo/'),
             ('Kaihou: o que vale em janeiro e fevereiro e o que falta definir', 'https://www.kaihou.com.br/analises/cbs-ibs-seletivo-adiados-1-de-marco/')],
 },
 {
  'slug': 'fiado-simples-nacional-imposto-dezembro-2026',
  'data': '2026-12-21',
  'tag': 'Impostos',
  'titulo': 'Fiado no Simples: o que ficar pra receber em 31/12 pode entrar no imposto de dezembro',
  'resumo': 'Quem é do Simples Nacional e paga imposto só quando o cliente paga vai ter que incluir o fiado em aberto na conta de dezembro. A guia vence em 20 de janeiro.',
  'ligeiro': ['Vale para microempresa e empresa de pequeno porte do Simples que usou o <b>regime de caixa</b> em 2026. O MEI, que paga guia fixa, fica fora.',
              'O que o cliente ainda dever em <b>31 de dezembro</b> entra na conta do imposto de dezembro, até parcela que só vence em 2027.',
              'Em 2027, venda a prazo paga imposto pela data da <b>nota</b>, mesmo se o cliente pagar depois.'],
  'corpo': """
<p>Você vendeu 10 fardos em dezembro e o cliente só paga em fevereiro. Até agora, quem é do Simples Nacional podia escolher pagar o imposto dessa venda só quando o dinheiro entrasse. O nome disso é regime de caixa, e ele acaba em 31 de dezembro.</p>
<p>A regra de passagem está na <b>Resolução CGSN nº 196/2026</b>, publicada em 24 de novembro. A Receita Federal explicou assim: o que não foi recebido até 31 de dezembro de 2026 entra na apuração de dezembro. Quando o cliente pagar, em 2027, esse valor não é cobrado de novo.</p>
<h2>Isso vale pra você?</h2>
<table><tr><th>Sua situação em 2026</th><th>O que acontece</th></tr>
<tr><td>MEI, guia fixa todo mês</td><td>Não muda nada por causa dessa regra.</td></tr>
<tr><td>Simples, imposto pela data da venda (competência)</td><td>O fiado já entrou na conta quando você vendeu. Não tem nada a somar.</td></tr>
<tr><td>Simples, imposto quando recebe (caixa)</td><td>O fiado em aberto em 31/12 entra na guia de dezembro.</td></tr></table>
<p>Não sabe qual é o seu? Pergunte ao contador: "em 2026 eu estou no caixa ou na competência?". É ele quem faz essa escolha no sistema da Receita.</p>
<h2>Quanto isso pesa</h2>
<p>O Juan tem uma fábrica de mochila no Pari e está no regime de caixa. Ele fecha o ano com R$ 30 mil na rua, em parcelas que vencem até março. Se o Simples dele fosse de 6%, seriam <b>R$ 1.800 a mais</b> na guia de dezembro, que vence em <b>20 de janeiro</b>. O percentual é só um exemplo, o seu pode ser outro.</p>
<p>O imposto sai em janeiro e parte do dinheiro só chega em março. E janeiro já costuma ser fraco de venda. Por isso é bom saber o valor antes da virada.</p>
<h2>E o cliente que não paga?</h2>
<p>O texto da Receita fala em valores não recebidos e não separa quem está em dia de quem deu calote. Também não achamos regra que devolva o imposto de uma venda que nunca foi paga. Se você tem dívida velha no caderno, leve o caso pro contador antes de fechar dezembro.</p>
<p>Mercadoria devolvida é outra história. Segundo o conselho de contabilidade de Mato Grosso, se uma venda de 2026 for cancelada ou devolvida em 2027, a correção é feita no mês em que ela pagou imposto.</p>
<h2>De janeiro em diante</h2>
<p>Pra todo mundo que apura pelo Simples, a venda conta quando a nota é emitida. Vendeu em janeiro pra receber em abril? O imposto é de janeiro. Então o prazo que você dá pro cliente também precisa caber no seu bolso. Pedir uma entrada que cubra pelo menos o imposto já ajuda.</p>
<h2>A reforma não ia ser adiada?</h2>
<p>O governo propôs ao STF passar o começo da cobrança cheia dos impostos novos, CBS e IBS, de 1º de janeiro para 1º de março de 2027. Até 21 de dezembro o Supremo não tinha aprovado. O comunicado oficial não fala do Simples nem do fiado. Enquanto não sair nada diferente, faça a conta com a regra que está valendo.</p>
<div class="caixa-madrugo"><b>No MadruGO</b><p>O contador vai pedir a lista do que você tem pra receber. Se está anotado no robô, mande <code>manda o relatório do mês</code>. Vem um PDF com quanto falta receber e quem está atrasado. Pra ver um cliente só, pergunte <code>quanto a Maria me deve?</code>. E o fiado que ainda está no caderno, anote agora: <code>vendi 10 fardos pra Maria, ela paga dia 30</code>.</p></div>
<h2>O que fazer agora</h2>
<ol><li>Pergunte ao contador se você está no caixa ou na competência.</li>
<li>Se for caixa, liste quem te deve, quanto e quando vence. Inclua cartão e boleto que ainda não caíram.</li>
<li>Cobre o que já venceu. O imposto dessa venda vem de qualquer jeito, então é melhor o dinheiro já estar na mão.</li>
<li>Peça ao contador uma prévia da guia e separe o valor até <b>20 de janeiro de 2027</b>.</li></ol>
""",
  'fontes': [('Receita Federal: Comitê Gestor publica novas regras para o Simples Nacional (novembro de 2026)', 'https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/novembro/comite-gestor-do-simples-nacional-publica-novas-regras-para-o-simples-nacional-e-para-a-transicao-da-reforma-tributaria'),
             ('Ministério da Fazenda: mesma notícia, com a regra do regime de caixa (24/11/2026)', 'https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/novembro/comite-gestor-do-simples-nacional-publica-novas-regras-para-o-simples-nacional-e-para-a-transicao-da-reforma-tributaria'),
             ('Receita Federal: regime de caixa deixa de ser usado no Simples (agosto de 2026)', 'https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/agosto/regime-de-caixa-deixa-de-ser-utilizado-na-apuracao-do-simples-nacional'),
             ('CRC de Mato Grosso: novas regras do Simples e o encerramento de 2026 (24/11/2026)', 'https://www.crcmt.org.br/noticias/novas-regras-do-simples-nacional-impactam-o-encerramento-de-2026-e-o-planejamento-tributario-para-2027.html'),
             ('Trivium Contábil: fim do regime de caixa, MEI e vencimento da guia (30/11/2026)', 'https://triviumcontabil.com.br/regime-de-caixa-simples-nacional/'),
             ('Comitê Gestor do IBS: proposta de adiamento da reforma (19/12/2026)', 'https://cgibs.gov.br/mni')],
 },
 {
  'slug': 'incendio-predio-25-de-marco-dezembro-2026',
  'data': '2026-12-14',
  'tag': 'Notícias do Brás',
  'titulo': 'Incêndio em 4 prédios perto da 25 de Março: o que se sabe e o que fazer',
  'resumo': 'O fogo começou perto da meia-noite de domingo na Rua Comendador Afonso Kherlakian e foi controlado de manhã. Um prédio de sete andares ainda corre risco de desabar e as ruas em volta seguem fechadas.',
  'ligeiro': ['O fogo atingiu <b>quatro prédios</b> e foi controlado na manhã de segunda. Os bombeiros seguem no rescaldo.',
              'O prédio de sete andares ainda tem <b>risco de desabamento</b>. Não há previsão de quando a área será liberada.',
              'Ruas em volta estão fechadas. Ligue para a galeria antes de sair de casa.'],
  'corpo': """
<p>Um incêndio começou por volta das 23h56 de domingo, 13 de dezembro, num comércio da Rua Comendador Afonso Kherlakian, 80, na região da 25 de Março. O fogo se espalhou e atingiu quatro prédios. Segundo o governo do estado, foi controlado no começo da manhã de segunda.</p>
<p>Este texto foi atualizado às 15h de segunda, 14, com o que o governo de SP e os jornais tinham publicado até ali. Ainda pode mudar.</p>
<h2>O que se sabe até agora</h2>
<ul><li>Trabalharam cerca de 65 bombeiros e mais de 20 viaturas, segundo o governo do estado.</li>
<li>Os bombeiros fazem o rescaldo em três prédios. No prédio de sete andares o fogo ainda era combatido pelo lado de fora ao meio-dia.</li>
<li>Algumas paredes caíram e parte de uma fachada desabou. O prédio de sete andares tem colunas e vigas deformadas e pode cair.</li>
<li>O número de lojas atingidas ainda não bate: vários jornais falam em mais de 30, o Estadão fala em sete.</li>
<li>Um segurança teve queimaduras nas mãos e foi levado à UPA Vergueiro. Não há relato de outras vítimas.</li>
<li>A causa vai ser periciada. As autoridades também vão olhar se os prédios tinham o AVCB, o certificado dos bombeiros.</li></ul>
<h2>Ruas e lojas do entorno</h2>
<p>A CET fechou a Rua Comendador Afonso Kherlakian e cruzamentos da Carlos de Souza Nazaré com a 25 de Março e com a Prestes Maia, além da Senador Queirós com a Augusto Severo. Os ônibus da manhã rodaram normal.</p>
<p>Jornais falam em 20 imóveis interditados por precaução. A Defesa Civil ainda vai vistoriar a área depois que tudo esfriar, e só então define o que fica fechado. Não há previsão de liberação. A Univinco, associação dos lojistas da 25, disse que ainda não tinha informação oficial.</p>
<h2>Se a sua loja ou o seu fornecedor fica ali</h2>
<ol><li><b>Não vá às cegas.</b> Antes de sair, ligue para um vizinho de box ou para a administração da galeria. Área isolada não é lugar de buscar mercadoria.</li>
<li><b>Avise quem ia buscar pedido.</b> Mande mensagem para os revendedores que tinham retirada marcada. Diga onde e quando vai dar pra entregar. Em dezembro, cliente sem resposta compra de outro.</li>
<li><b>Se teve prejuízo, registre tudo.</b> Tire foto do que perdeu e junte as notas de compra da mercadoria. Seguro, aluguel e qualquer ajuda que aparecer vão pedir prova.</li>
<li><b>Se você compra de alguém dali,</b> confirme se o seu pedido ficou bem antes de prometer prazo para o seu cliente.</li></ol>
<h2>E para quem não foi atingido</h2>
<p>Muito box do centro guarda tudo no papel: o caderno do fiado, as notas, o controle do mês. Num incêndio, isso vai junto com a mercadoria. Em novembro os bombeiros já tinham feito fiscalização no comércio do Brás antes das compras de fim de ano. Vale olhar hoje mesmo o extintor, a fiação, as saídas e se o seu prédio tem AVCB em dia.</p>
<div class="caixa-madrugo"><b>No MadruGO</b><p>O que você anota no robô fica guardado fora da loja. Mande foto da nota de compra do tecido ou da mercadoria e ele guarda o comprovante. Anote o fiado assim: <code>vendi 10 fardos pra Maria, ela paga dia 30</code>. Se o caderno sumir, a lista de quem te deve continua no celular e no app Gestão, em app.madrugo.com.br.</p></div>
<h2>O que fazer agora</h2>
<ol><li>Se a sua loja fica perto, confirme com a galeria se dá pra abrir antes de sair de casa.</li>
<li>Avise os clientes que tinham retirada marcada.</li>
<li>Se perdeu mercadoria, fotografe e junte as notas.</li>
<li>Tire do papel o que não pode sumir: fiado, notas e contas do mês.</li></ol>
""",
  'fontes': [('Agência SP (governo do estado): bombeiros combatem incêndio na região da 25 de Março (14/12/2026)', 'https://www.agenciasp.sp.gov.br/seguranca-publica/corpo-de-bombeiros-de-sp-combate-incendio-na-regiao-da-25-de-marco/'),
             ('Terra/Estadão: incêndio na 25 de Março é controlado, mas há risco de desabamento (14/12/2026, 13h16)', 'https://www.terra.com.br/noticias/brasil/cidades/video-incendio-na-25-de-marco-e-controlado-mas-ha-risco-de-desabamento,d1747025012f94f150d321ff9ac0bc44i4qvq8rv.html'),
             ('Brasil 247: bombeiros iniciam rescaldo em 3 prédios na 25 de Março (14/12/2026)', 'https://www.brasil247.com/brasil/bombeiros-iniciam-fase-de-rescaldo-em-3-predios-na-25-de-marco-existe-risco-de-desabamento'),
             ('TVT News: incêndio na 25 de Março atinge 4 prédios (14/12/2026)', 'https://tvtnews.com.br/incendio-na-25-de-marco-atinge-predios-em-sp/'),
             ('Revista Oeste: incêndio atinge mais de 30 lojas (14/12/2026)', 'https://revistaoeste.com/brasil/incendio-na-25-de-marco-atinge-mais-de-30-lojas-e-deixa-predio-sob-risco-de-desabar/'),
             ('Polícia Militar de SP: bombeiros intensificam fiscalização no Brás para o fim de ano', 'https://portaldenoticias.policiamilitar.sp.gov.br/corpo-de-bombeiros-intensifica-fiscalizacao-no-bras-para-garantir-seguranca-nas-compras-de-fim-de-ano/')],
 },
 {
  'slug': 'passou-limite-mei-2026-o-que-fazer-janeiro',
  'data': '2026-12-14',
  'tag': 'MEI',
  'titulo': 'Vendeu mais de R$ 81 mil em 2026? Veja se você continua MEI em 2027',
  'resumo': 'Uma resolução nova diz o que acontece com quem estourou o limite deste ano. Tem quem fica MEI sozinho, tem quem precisa pedir de novo até 29 de janeiro e tem quem sai de vez.',
  'ligeiro': ['Vendeu até <b>R$ 97.200</b> em 2026? Continua MEI em 2027 sem pedir nada.',
              'Ficou entre <b>R$ 97.200 e R$ 110 mil</b>? Vira microempresa, mas pode pedir pra voltar ao MEI até <b>29 de janeiro</b>.',
              'Passou de <b>R$ 110 mil</b>? Não dá pra voltar ao MEI em 2027.'],
  'corpo': """
<p>O limite do MEI em 2026 ainda é R$ 81 mil. Muita confecção do Brás passou disso neste ano, ainda mais quem vende fardo para revendedor. A dúvida no balcão é uma só: e agora, perco o MEI?</p>
<p>A resposta saiu em 25 de novembro, no Diário Oficial. A <b>Resolução CGSN nº 198/2026</b> ajustou as regras do MEI ao teto novo de R$ 110 mil, que vale a partir de 1º de janeiro de 2027. E criou uma regra de passagem para quem estourou o limite em 2026.</p>
<h2>Faça a conta pelo que você vendeu em 2026</h2>
<table><tr><th>Quanto você vendeu em 2026</th><th>O que acontece</th></tr>
<tr><td>Até R$ 81.000</td><td>Nada muda. Segue MEI.</td></tr>
<tr><td>De R$ 81.000 até R$ 97.200 (até 20% acima)</td><td>Continua MEI em 2027 automaticamente.</td></tr>
<tr><td>De R$ 97.200 até R$ 110.000</td><td>Sai do MEI desde janeiro de 2026 e vira microempresa. Pode pedir pra voltar ao MEI em janeiro de 2027.</td></tr>
<tr><td>Acima de R$ 110.000</td><td>Sai do MEI e não pode voltar em 2027. Segue como microempresa no Simples.</td></tr></table>
<h2>Um exemplo do Brás</h2>
<p>A Rosa tem uma confecção pequena no Pari e vendeu R$ 100 mil em 2026. Ela passou dos R$ 97.200, então não fica MEI sozinha. Mas está abaixo de R$ 110 mil, então pode pedir a volta. O pedido é feito no Portal do Simples Nacional e o prazo vai até o último dia útil de janeiro, que em 2027 cai na sexta, <b>29 de janeiro</b>.</p>
<p>Tem um porém. Como ela sai do MEI com data de janeiro de 2026, precisa acertar o imposto do Simples de cada mês deste ano, com juros e multa. Contadores avisam também que o pedido não é automático e pode ser negado se houver dívida ou cadastro com problema.</p>
<p>Se ela tivesse vendido R$ 90 mil, ficaria MEI sem pedir nada. Mesmo assim, contadores dizem que pode haver uma guia a mais sobre o valor que passou dos R$ 81 mil. Ainda não há consenso sobre isso, então confirme com o seu contador.</p>
<h2>Por que janeiro é o mês que importa</h2>
<p>Quem perder o dia 29 de janeiro fica como microempresa o ano todo de 2027. Microempresa tem mais obrigação e, em geral, paga mais que os R$ 82,05 fixos do DAS. E dezembro ainda está contando: cada venda deste mês entra no total de 2026.</p>
<div class="caixa-madrugo"><b>No MadruGO</b><p>Pra saber em qual faixa você está, o total do ano precisa estar certo. Anote toda venda, até a pequena: <code>vendi 10 fardos pra Maria</code>. No fim do mês, pergunte <code>quanto sobrou esse mês?</code> e peça o relatório em PDF pra levar ao contador. Com o caixa anotado, ele faz a conta da faixa em minutos.</p></div>
<h2>O que fazer agora</h2>
<ol><li>Some tudo o que você vendeu de janeiro até hoje e estime dezembro.</li>
<li>Veja em qual linha da tabela você cai.</li>
<li>Se ficou entre R$ 97.200 e R$ 110 mil, fale com o contador ainda em dezembro, acerte as dívidas e faça o pedido até <b>29 de janeiro de 2027</b>.</li>
<li>Se ficou acima de R$ 110 mil, peça ao contador pra organizar a microempresa desde já.</li></ol>
""",
  'fontes': [('Portal CPA: texto da Resolução CGSN nº 198/2026 (DOU de 25/11/2026)', 'https://netcpa.com.br/colunas/resolucao-cgsn-no-1982026-altera-a-resolucao-cgsn-no-140-de-22-de-maio-de-2018-que-dispoe-sobre-o-simples-nacional/28718'),
             ('Senior: Resolução CGSN nº 198/2026 altera regras do MEI (26/11/2026)', 'https://documentacao.senior.com.br/exigenciaslegais/noticias/federal/2026/2026-11-26-simples-nacional-resolucao-cgsn-no-198-2026-comite-gestor-altera-regras-aplicaveis-ao-mei'),
             ('Receita Federal: opção pelo Simei permanece em janeiro (25/09/2026)', 'https://www.gov.br/receitafederal/pt-br/assuntos/noticias/2026/setembro/opcao-pelo-simei-permanece-em-janeiro'),
             ('ACIES Contabilidade: faturou mais de R$ 81 mil em 2026? (27/11/2026)', 'https://www.blog.aciescontabilidade.com.br/post/mei-faturou-acima-81-mil-2026-resolucao-cgsn-198-continua-mei-2027-limite-110-mil'),
             ('Calculadora Contábil: teto do MEI em 2027 e o excesso de 2026 (11/12/2026)', 'https://www.calculadoracontabil.com.br/blog/limite-mei-2027-110-mil-excesso-2026')],
 },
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
CSP = "default-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'none'; form-action 'self'"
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
<link href="{pre}assets/fontes/fontes.css" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header>
  <div class="miolo topo"><a href="/" aria-label="MadruGO"><img src="{pre}assets/madrugo-logo-claro.svg" alt="MadruGO" width="185" height="40"></a><a href="/blog/" style="color:#fff;font-weight:700;text-decoration:none">Blog</a></div>
  {miolo[0]}
</header>
<main class="miolo">{miolo[1]}</main>
<footer><div class="miolo">MadruGO · Anota, controla e resolve. · <a href="/">Site</a> · <a href="/manual/">Manual</a> · <a href="/blog/">Blog</a> · <a href="/privacidade/">Privacidade</a> · <a href="/termos/">Termos</a> · <a href="/termos/#cancelar">Cancelar</a></div></footer>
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
