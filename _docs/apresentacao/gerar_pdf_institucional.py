# Gera o PDF institucional da ITA Tecnologia Educacional (10/12/2026).
# Uso: python gerar_pdf_institucional.py   ->  ITA_Institucional_2026.pdf nesta pasta
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Image, Table,
                                TableStyle, PageBreak, KeepTogether, NextPageTemplate)

AQUI = os.path.dirname(os.path.abspath(__file__))
TELAS = os.path.join(AQUI, "telas")
SAIDA = os.path.join(AQUI, "ITA_Institucional_2026.pdf")

AZUL, OURO, VERDE, VERM = HexColor("#1e3a5f"), HexColor("#f5a623"), HexColor("#27ae60"), HexColor("#e74c3c")
CINZA, FUNDO, ESCURO = HexColor("#5b6472"), HexColor("#f0f4f8"), HexColor("#12263f")
L, A = A4

st = {
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=22, leading=27, textColor=AZUL, spaceAfter=4),
    "kick": ParagraphStyle("kick", fontName="Helvetica-Bold", fontSize=8.5, leading=11, textColor=OURO, spaceAfter=2),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13, leading=17, textColor=AZUL, spaceBefore=8, spaceAfter=4),
    "p": ParagraphStyle("p", fontName="Helvetica", fontSize=10, leading=14.5, textColor=HexColor("#2b3340"), alignment=TA_JUSTIFY, spaceAfter=6),
    "pc": ParagraphStyle("pc", fontName="Helvetica", fontSize=8.5, leading=11, textColor=CINZA, alignment=TA_CENTER, spaceAfter=8),
    "li": ParagraphStyle("li", fontName="Helvetica", fontSize=10, leading=14, textColor=HexColor("#2b3340"), alignment=TA_JUSTIFY, leftIndent=12, bulletIndent=2, spaceAfter=3),
    "cel": ParagraphStyle("cel", fontName="Helvetica", fontSize=9, leading=12, textColor=HexColor("#2b3340"), alignment=TA_LEFT),
    "celb": ParagraphStyle("celb", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=AZUL),
    "celw": ParagraphStyle("celw", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=white),
}

def P(t, s="p"): return Paragraph(t, st[s])
def itens(lista): return [Paragraph(t, st["li"], bulletText="•") for t in lista]
def tela(nome, legenda, largura=170 * mm):
    caminho = os.path.join(TELAS, nome)
    from PIL import Image as Im
    w, h = Im.open(caminho).size
    img = Image(caminho, width=largura, height=largura * h / w)
    img.hAlign = "CENTER"
    return KeepTogether([img, Spacer(1, 3), P(legenda, "pc")])

def tabela(linhas, larguras, cab=True, zebra=True):
    dados = [[P(c, "celw" if (cab and i == 0) else ("celb" if j == 0 else "cel")) for j, c in enumerate(l)] for i, l in enumerate(linhas)]
    t = Table(dados, colWidths=larguras, repeatRows=1 if cab else 0)
    estilo = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
              ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
              ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#dfe5ee"))]
    if cab: estilo.append(("BACKGROUND", (0, 0), (-1, 0), AZUL))
    if zebra:
        for i in range(1 if cab else 0, len(linhas)):
            if i % 2 == 0: estilo.append(("BACKGROUND", (0, i), (-1, i), FUNDO))
    t.setStyle(TableStyle(estilo))
    return t

def passos(titulo, cor, lista):
    linhas = [[P(f"<font color='white'><b>{i + 1}</b></font>", "cel"), P(f"<b>{a}</b><br/>{b}", "cel")] for i, (a, b) in enumerate(lista)]
    t = Table(linhas, colWidths=[9 * mm, 161 * mm])
    estilo = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("BACKGROUND", (0, 0), (0, -1), cor), ("ALIGN", (0, 0), (0, -1), "CENTER"),
              ("LINEBELOW", (0, 0), (-1, -1), 2, white), ("BACKGROUND", (1, 0), (1, -1), FUNDO),
              ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]
    t.setStyle(TableStyle(estilo))
    return [P(titulo, "h2"), t, Spacer(1, 6)]

# ── Páginas ─────────────────────────────────────────────────────────────
def capa(c, d):
    c.saveState()
    c.setFillColor(ESCURO); c.rect(0, 0, L, A, fill=1, stroke=0)
    c.setFillColor(AZUL); c.rect(0, A * 0.38, L, A * 0.62, fill=1, stroke=0)
    c.setFillColor(OURO); c.rect(0, A * 0.38 - 4, L, 4, fill=1, stroke=0)
    c.setFillColor(OURO); c.roundRect(22 * mm, A - 48 * mm, 14 * mm, 14 * mm, 3 * mm, fill=1, stroke=0)
    c.setFillColor(white); c.setFont("Helvetica-Bold", 13); c.drawString(40 * mm, A - 39 * mm, "ITA TECNOLOGIA")
    c.setFillColor(OURO); c.setFont("Helvetica", 9); c.drawString(40 * mm, A - 44.5 * mm, "E D U C A C I O N A L")
    c.setFillColor(OURO); c.setFont("Helvetica-Bold", 10); c.drawString(22 * mm, A - 92 * mm, "APRESENTAÇÃO INSTITUCIONAL · 2026")
    c.setFillColor(white); c.setFont("Helvetica-Bold", 32)
    for i, t in enumerate(["Tecnologia que", "coloca o aluno no", "centro da aula"]):
        c.drawString(22 * mm, A - (108 + i * 13) * mm, t)
    c.setFont("Helvetica", 12); c.setFillColor(HexColor("#c9d6e8"))
    c.drawString(22 * mm, A - 158 * mm, "ItaGame (escola e professor)  +  Sala Alunos Conectados (aluno)")
    c.setFillColor(white); c.setFont("Helvetica-Bold", 11)
    c.drawString(22 * mm, 60 * mm, "O que é, como foi desenvolvida, o que oferece,")
    c.drawString(22 * mm, 54 * mm, "passo a passo de uso e segurança dos dados.")
    c.setFont("Helvetica", 9); c.setFillColor(HexColor("#9fb2cc"))
    c.drawString(22 * mm, 24 * mm, "Itapipoca, Ceará · itatecnologiaeducacional.tech · dezembro de 2026")
    c.restoreState()

def rodape(c, d):
    c.saveState()
    c.setFillColor(AZUL); c.rect(0, A - 9 * mm, L, 9 * mm, fill=1, stroke=0)
    c.setFillColor(OURO); c.rect(0, A - 9 * mm - 1.2, L, 1.2, fill=1, stroke=0)
    c.setFillColor(white); c.setFont("Helvetica-Bold", 8); c.drawString(20 * mm, A - 6 * mm, "ITA TECNOLOGIA EDUCACIONAL")
    c.setFillColor(OURO); c.setFont("Helvetica", 8); c.drawRightString(L - 20 * mm, A - 6 * mm, "ItaGame + Sala Alunos Conectados")
    c.setFillColor(CINZA); c.setFont("Helvetica", 7.5)
    c.drawString(20 * mm, 10 * mm, "Apresentação institucional · dezembro de 2026")
    c.drawRightString(L - 20 * mm, 10 * mm, f"página {d.page}")
    c.restoreState()

doc = BaseDocTemplate(SAIDA, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=18 * mm,
                      title="ITA Tecnologia Educacional · Apresentação institucional", author="ITA Tecnologia Educacional")
quadro = Frame(20 * mm, 16 * mm, L - 40 * mm, A - 34 * mm, id="q")
doc.addPageTemplates([PageTemplate(id="capa", frames=[quadro], onPage=capa), PageTemplate(id="miolo", frames=[quadro], onPage=rodape)])

h = [NextPageTemplate("miolo"), PageBreak()]

# 1. Quem somos
h += [P("QUEM SOMOS", "kick"), P("Uma plataforma que nasceu dentro da sala de aula", "h1"),
      P("A ITA Tecnologia Educacional é uma iniciativa de Itapipoca, no Ceará, criada pelo professor Genezio, que leciona Robótica, "
        "Cultura Maker e Empreendedorismo Digital no CEITEC (Centro Educacional de Inovação e Tecnologia). A ideia surgiu de uma "
        "necessidade real: o professor passa horas preparando material, fazendo chamada, corrigindo provas e procurando jeitos de "
        "prender a atenção de turmas grandes, quase sempre com ferramentas soltas, em inglês ou pagas em dólar."),
      P("A resposta foi construir, junto com os próprios alunos e professores, um ecossistema brasileiro, em português e pensado "
        "para a escola pública: um painel único para a escola e o professor (ItaGame) e um ambiente de jogos e desafios para o "
        "aluno (Sala Alunos Conectados), conversando entre si com um login só."),
      Spacer(1, 4),
      tabela([["Número real", "O que significa"],
              ["241 alunos", "ligados entre o painel e a Sala, com código de acesso individual, no CEITEC"],
              ["106 atividades", "criadas no ItaGame, muitas geradas com inteligência artificial"],
              ["66 salas ao vivo", "aplicadas em sala de aula, com placar em tempo real"],
              ["572 alunos", "com resultado de prova corrigida automaticamente pelo Corretor de Provas"],
              ["100+ jogos", "e atividades disponíveis para o aluno na Sala Alunos Conectados"]],
             [38 * mm, 132 * mm]),
      Spacer(1, 8),
      tela("01_site_ita.jpg", "Site da empresa: itatecnologiaeducacional.tech")]

# 2. Como foi desenvolvida
h += [PageBreak(), P("COMO FOI DESENVOLVIDA", "kick"), P("Feita em sala, testada com aluno de verdade", "h1"),
      P("O desenvolvimento seguiu o ritmo da escola. Cada função nova era usada na semana seguinte com as turmas do 8º e do 9º ano "
        "do CEITEC, ajustada com o que os alunos e professores diziam e só depois liberada para outras escolas. Assim nasceram a "
        "chamada com carteirinha e QR code, os jogos ao vivo na lousa, a gincana por equipes, o corretor de provas e os geradores "
        "de atividade."),
      P("Em 2026 o projeto tinha três sistemas separados (o site antigo da ITA, o ItaGame e a Sala). Em dezembro eles foram "
        "unificados em sete etapas, sem parar as aulas: login único, cadastro único de turma e aluno, separação total entre escolas, "
        "gestão escolar levada para o ItaGame, retirada das funções repetidas e preparação para venda a outras escolas."),
      P("Tecnologias usadas", "h2"),
      tabela([["Camada", "Tecnologia", "Por que"],
              ["Painel ItaGame", "Next.js, React, TypeScript, Prisma", "rápido, moderno e fácil de manter"],
              ["Sala do aluno", "React, Vite, Node.js (Express)", "leve no celular e no tablet da escola"],
              ["Banco de dados", "PostgreSQL", "padrão de mercado, confiável e gratuito"],
              ["Inteligência artificial", "modelos de linguagem via API", "gerar atividades, provas e corrigir redação"],
              ["Servidor", "VPS Linux com Docker e Nginx", "cada sistema isolado no seu contêiner"],
              ["Código", "Git e GitHub", "histórico de cada mudança e cópia do código"]],
             [38 * mm, 62 * mm, 70 * mm]),
      Spacer(1, 6),
      P("Arquitetura em uma frase", "h2"),
      tabela([["Site da empresa", "ItaGame (painel)", "Sala Alunos Conectados"],
              ["Vitrine, planos e contato. Botões Entrar levam para os produtos.",
               "Coordenação e professores: turmas, alunos, presença, IA, provas, relatórios e plano da escola.",
               "Aluno entra com código. Jogos, desafios, XP, ranking e campeonatos, separados por escola."]],
             [56 * mm, 57 * mm, 57 * mm]),
      P("O professor entra no ItaGame e clica em Abrir a Sala: um passe assinado e de uso único leva ele para a Sala já logado. "
        "Turma e aluno são cadastrados uma vez no ItaGame e aparecem sozinhos na Sala.", "p")]

# 3. O que oferece
h += [PageBreak(), P("O QUE OFERECE", "kick"), P("Tudo o que a escola usa no dia a dia, em um lugar", "h1"),
      tabela([["Módulo", "O que faz"],
              ["Turmas e alunos", "Cadastro único, busca, foto do aluno, perfil com frequência, XP e avaliações, transferência de turma."],
              ["Carteirinha com QR", "Crachá do aluno pronto para imprimir, 9 por folha A4. O QR registra presença."],
              ["Presença", "Chamada à mão (P, F, J) ou pelo scanner da câmera lendo a carteirinha. Histórico de 15 dias."],
              ["Criar com IA", "Gera quiz, provas e atividades a partir do tema e da série. Correção de redação com IA."],
              ["Geradores", "Folhas prontas sem IA: contas, caça-palavras, cruzadinha, labirinto, relógio e outras."],
              ["Corretor de Provas", "Prova em papel corrigida pela câmera. Resultado por aluno, questão por questão."],
              ["Desempenho", "Média geral, aprovados, alunos em risco, média por turma e por disciplina."],
              ["Sala Maker", "Agenda do laboratório, projetos, equipamentos, inscrições e presença dos alunos."],
              ["SPAECE e BNCC", "Simulados e trilhas alinhados às avaliações externas e à BNCC Computação."],
              ["Sala Alunos Conectados", "Mais de 100 jogos, desafios, missão do dia, ranking, selos, campeonatos e jogos ao vivo na lousa."],
              ["Painel da escola", "Coordenação acompanha os professores, as turmas e o uso da plataforma."]],
             [42 * mm, 128 * mm]),
      Spacer(1, 8),
      tela("03_dashboard.jpg", "Painel do professor no ItaGame")]

# 4. Soluções
h += [PageBreak(), P("SOLUÇÕES", "kick"), P("Problemas reais da escola e como a plataforma resolve", "h1"),
      tabela([["Problema", "Solução na plataforma"],
              ["Chamada demorada no papel e perdida no fim do bimestre", "Chamada em um clique ou pelo QR da carteirinha, com histórico e frequência de cada aluno."],
              ["Professor sem tempo para montar atividade", "IA monta quiz e prova em segundos, e os geradores fazem folhas prontas para imprimir."],
              ["Correção de prova toma o fim de semana", "Corretor lê o gabarito pela câmera e entrega a nota e o erro de cada questão."],
              ["Coordenação não enxerga onde a turma está fraca", "Desempenho por turma e por disciplina e lista de alunos em risco."],
              ["Aluno desmotivado", "XP, níveis, selos, ranking e jogos ao vivo transformam a aula em desafio."],
              ["Ferramentas espalhadas e senhas demais", "Um login só para o professor e só um código para o aluno."],
              ["Medo de expor dados de menores", "Cada escola isolada, termos de uso, autorização dos pais e cópia de segurança diária."]],
             [62 * mm, 108 * mm]),
      Spacer(1, 8),
      tela("11_desempenho.jpg", "Desempenho acadêmico com as notas do Corretor de Provas", 160 * mm)]

# 5. Passo a passo
h += [PageBreak(), P("PASSO A PASSO", "kick"), P("Como cada pessoa usa a plataforma", "h1")]
h += passos("Gestor ou coordenação", AZUL, [
    ("Cadastrar a escola", "Em itagame.itatecnologiaeducacional.tech/cadastro-escola: nome da escola, cidade, WhatsApp, seus dados e aceite dos termos."),
    ("Ativar o plano", "A equipe da ITA chama no WhatsApp, combina o plano da escola e libera o acesso no mesmo dia."),
    ("Convidar os professores", "Menu Escola → Painel da escola → adicionar professor pelo e-mail. O plano da escola vale para todos."),
    ("Acompanhar", "Painel da escola, Desempenho e Resultados do Corretor mostram como cada turma está indo."),
    ("Autorização dos pais", "Na turma, botão Autorização dos pais: imprime uma por aluno para a família assinar."),
])
h += passos("Professor", OURO, [
    ("Entrar", "itagame.itatecnologiaeducacional.tech → Entrar com e-mail e senha."),
    ("Criar a turma", "Turmas e alunos → Nova Turma. Colar a lista de nomes ou importar planilha. Os alunos vão sozinhos para a Sala."),
    ("Fotos e carteirinhas", "Na turma: Tirar Fotos (câmera, um aluno depois do outro) e depois Carteirinhas → Imprimir todas."),
    ("Fazer a chamada", "Presença → escolher a turma → P, F ou J, ou Scanner da carteirinha pela câmera."),
    ("Criar atividade com IA", "Gerar atividade → tipo, disciplina, série e tema → Gerar. Aplicar ao vivo ou imprimir."),
    ("Abrir a Sala na lousa", "Menu Jogos, gincana e quiz na Sala: abre a Sala já logado, com jogos ao vivo por equipe."),
])
h += passos("Aluno", VERDE, [
    ("Entrar", "salaalunosconectados.itatecnologiaeducacional.tech → Já tenho meu código. Só o código da carteirinha, sem e-mail."),
    ("Jogar e aprender", "Desafios, missão do dia, jogos de matemática, lógica, robótica e muito mais. Cada acerto vale XP."),
    ("Subir de nível", "XP vira nível, selos e posição no ranking da turma e da escola."),
    ("Participar ao vivo", "Quando o professor abre um jogo na lousa, o aluno entra pelo QR e joga com a turma."),
    ("Registrar presença", "Mostrar a carteirinha para o QR na entrada da aula."),
])

# 6. Segurança
h += [PageBreak(), P("SEGURANÇA E LGPD", "kick"), P("Dados de alunos tratados com o cuidado que exigem", "h1"),
      P("Como a plataforma guarda dados de crianças e adolescentes, a segurança foi tratada como requisito desde o início, e não "
        "como acabamento. Estes são os controles que já estão funcionando:"),
      tabela([["Área", "Como está protegido hoje"],
              ["Acesso", "Todos os endereços usam HTTPS. Senhas guardadas com criptografia (bcrypt), nunca em texto. Sessão do painel em cookie criptografado."],
              ["Login único", "Passagem do ItaGame para a Sala com passe assinado digitalmente, válido por 2 minutos e de uso único."],
              ["Integração", "ItaGame e Sala conversam de servidor para servidor com chave secreta e assinatura que expira em 1 minuto."],
              ["Papéis", "Dono da plataforma, coordenação, professor e aluno, cada um vê só o que lhe cabe. Acesso restrito para colaborador."],
              ["Separação por escola", "Turmas, alunos, ranking, campeonatos e painel separados por escola. Uma escola não vê a outra."],
              ["Aluno", "Entra só com código e PIN, sem e-mail nem senha pessoal. Bloqueio automático depois de tentativas erradas de PIN."],
              ["Cópias de segurança", "Todos os bancos copiados todo dia de madrugada. Cópia também no Google Drive (30 dias). Teste semanal de restauração."],
              ["LGPD", "Termos de Uso e Política de Privacidade com aceite registrado. Autorização dos responsáveis por aluno. Não pede CPF, endereço nem localização."],
              ["Segredos e código", "Chaves e senhas de serviço fora do código, em arquivos de ambiente. Código com histórico no GitHub. Cada sistema no seu contêiner."]],
             [36 * mm, 134 * mm]),
      Spacer(1, 6),
      P("Próximos passos de segurança", "h2"),
      *itens(["Criptografar as cópias de segurança que vão para a nuvem.",
              "Separar o banco de dados em um segundo servidor quando entrarem mais escolas.",
              "Revisão jurídica dos Termos e da Política de Privacidade antes da venda em escala.",
              "Registro de acessos do painel para auditoria da coordenação."])]

# 7. Telas
h += [PageBreak(), P("TELAS REAIS", "kick"), P("Como a plataforma aparece para quem usa", "h1"),
      P("Imagens tiradas da plataforma em funcionamento. Para não expor alunos reais, foi usada uma turma de demonstração com "
        "nomes fictícios."),
      tela("05_turma.jpg", "Tela da turma: código das Trilhas, ligação com a Sala, abas e ações", 165 * mm),
      tela("06_perfil_aluno.jpg", "Perfil do aluno: frequência, XP, nível, PIN e avaliações", 165 * mm),
      PageBreak(),
      tela("08_carteirinhas_turma.jpg", "Carteirinhas da turma com QR, prontas para imprimir", 165 * mm),
      tela("16_sala_alunos.jpg", "Sala Alunos Conectados: a porta de entrada do aluno", 165 * mm)]

# 8. Modelo e contato
h += [PageBreak(), P("MODELO DE NEGÓCIO", "kick"), P("Pronta para crescer como startup", "h1"),
      tabela([["Para quem", "Como funciona"],
              ["Professor", "Plano Pro individual: R$ 24,99 por mês ou R$ 49,99 por ano, pago online pelo Mercado Pago."],
              ["Escola", "Plano da escola combinado com a ITA e ativado pelo painel de administração. Libera coordenação e todos os professores."],
              ["Formação", "Formação em IA aplicada à educação, robótica e cultura maker, com certificado."],
              ["Aluno", "Sempre gratuito. Quem paga é a escola ou o professor."]],
             [36 * mm, 134 * mm]),
      Spacer(1, 6),
      P("Por que pode virar startup", "h2"),
      *itens(["Produto já em uso diário com alunos reais, não é protótipo.",
              "Custo baixo de operação: um servidor e software livre.",
              "Mercado enorme: escolas públicas e privadas do Ceará e do Brasil, com forte demanda por tecnologia, IA e avaliação externa.",
              "Cadastro de escola pelo próprio cliente e separação por escola já prontos para atender várias escolas.",
              "Marca, site e processo de ativação definidos."]),
      Spacer(1, 10),
      P("Contato", "h2"),
      P("<b>ITA Tecnologia Educacional</b> · Itapipoca, Ceará<br/>"
        "Site: itatecnologiaeducacional.tech · Painel: itagame.itatecnologiaeducacional.tech<br/>"
        "Alunos: salaalunosconectados.itatecnologiaeducacional.tech · WhatsApp: (88) 98841-1890", "p")]

doc.build(h)
print("PDF:", SAIDA)
