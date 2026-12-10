# Gera o PDF "Perguntas e respostas" para a apresentação da ITA
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, KeepTogether, Table, TableStyle

AZUL, OURO, CINZA, FUNDO = HexColor("#1e3a5f"), HexColor("#f5a623"), HexColor("#5b6472"), HexColor("#f0f4f8")
TXT = HexColor("#2b3340")
st = {
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=22, leading=27, textColor=AZUL, spaceAfter=4),
    "sub": ParagraphStyle("sub", fontName="Helvetica", fontSize=10.5, leading=15, textColor=CINZA, alignment=TA_JUSTIFY, spaceAfter=10),
    "bloco": ParagraphStyle("bloco", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=white),
    "q": ParagraphStyle("q", fontName="Helvetica-Bold", fontSize=10.5, leading=14, textColor=AZUL, spaceAfter=3),
    "r": ParagraphStyle("r", fontName="Helvetica", fontSize=10, leading=14.2, textColor=TXT, alignment=TA_JUSTIFY),
    "dica": ParagraphStyle("dica", fontName="Helvetica-Oblique", fontSize=9, leading=12.5, textColor=HexColor("#8a5a00"), alignment=TA_JUSTIFY, spaceBefore=3),
}

BLOCOS = [
("1. Perguntas técnicas", [
("Qual é a tecnologia usada?",
 "O painel do gestor e do professor (ItaGame) é feito em Next.js com React e TypeScript, com banco PostgreSQL. A Sala Alunos Conectados usa React no navegador e Node.js no servidor, também com PostgreSQL. Tudo roda em contêineres Docker, atrás do Nginx, num servidor próprio (VPS) com Ubuntu. São tecnologias usadas por empresas grandes, com muita gente no mercado que sabe trabalhar com elas.", None),
("Onde ficam os dados? Na nuvem?",
 "Ficam num servidor dedicado contratado na Hostinger, que é um provedor de nuvem. Não é um computador da escola. Além disso, todo dia é feita uma cópia de segurança, que também vai para o Google Drive.", None),
("Aguenta muitas escolas ao mesmo tempo?",
 "Hoje atende o CEITEC com folga, com turmas jogando ao vivo ao mesmo tempo. Para crescer, a arquitetura já permite: cada sistema está em contêiner separado, então dá para colocar mais memória no servidor ou dividir em mais servidores sem reescrever o código. O banco PostgreSQL aguenta milhões de registros.",
 "Se perguntarem números exatos de capacidade, diga que o próximo passo é fazer um teste de carga antes de abrir para muitas escolas."),
("Funciona no celular? Precisa instalar aplicativo?",
 "Funciona no navegador do celular, do tablet e do computador. Não precisa instalar nada. O aluno abre o link ou lê o QR da carteirinha e já entra.", None),
("Funciona sem internet?",
 "Não. A plataforma precisa de internet, porque os jogos são ao vivo e os dados ficam no servidor. Ela foi pensada para funcionar bem com internet simples de escola pública e celular comum.", None),
("Como as três partes conversam entre si?",
 "O ItaGame é o painel central. Quando o professor clica em \"Abrir a Sala\", o ItaGame gera um passe assinado digitalmente que vale só 2 minutos e só pode ser usado uma vez. A Sala confere a assinatura e deixa entrar sem pedir senha de novo. Turmas e alunos criados no ItaGame vão sozinhos para a Sala por uma ligação também assinada.", None),
("Onde entra a inteligência artificial?",
 "A IA ajuda o professor a criar atividades, questões e provas a partir do tema da aula. Também existem dez geradores próprios, feitos por regra, que funcionam sem IA e sem custo por uso. Isso mantém o custo baixo mesmo com muitas escolas.", None),
("Quanto custa manter no ar?",
 "O custo principal é o aluguel do servidor e o uso da IA, que é pago por uso. Como os geradores próprios não usam IA, o custo por aluno é baixo. O valor exato depende do número de escolas.",
 "Leve anotado quanto você paga hoje por mês no servidor e na IA, caso perguntem."),
("Como é feita uma atualização? A escola para?",
 "O código fica guardado no GitHub, com histórico de cada mudança. A atualização é publicada no servidor em poucos minutos, sem parar a escola. Se algo der errado, dá para voltar para a versão anterior.", None),
("Dá para integrar com o sistema da Secretaria (SIGE, Professor Online)?",
 "Ainda não existe integração automática. É um próximo passo possível: importar turmas e alunos por planilha ou pela ligação que a Secretaria oferecer. Hoje o professor cadastra a turma uma vez e ela vai sozinha para todas as partes.", None),
("Quem desenvolveu? E se você sair, quem mantém?",
 "Fui eu, professor, usando assistentes de inteligência artificial para programar. O código está organizado, guardado no GitHub e usa tecnologias comuns no mercado, então outro programador consegue continuar. Formar uma equipe técnica é exatamente um dos objetivos de virar startup.",
 "Essa é uma pergunta comum em banca. Responda com tranquilidade: é um risco conhecido e o plano é justamente montar equipe."),
("Tem testes automáticos?",
 "Cada mudança é testada na prática antes de liberar, primeiro no meu perfil de administrador e depois com a turma. Os backups também passam por teste de restauração toda semana. Ampliar os testes automáticos faz parte do plano de crescimento.", None),
]),
("2. Segurança e LGPD", [
("Os dados dos alunos estão seguros?",
 "Sim. O site usa HTTPS, que embaralha tudo o que passa pela internet. As senhas são guardadas com bcrypt, que é um tipo de cofre: nem eu consigo ver a senha de ninguém. A sessão fica num cookie criptografado. Cada pessoa tem um papel (administrador, escola, professor, aluno) e só vê o que o papel permite.", None),
("Uma escola pode ver os dados de outra?",
 "Não. Cada escola fica separada. A conta de uma escola só vê as próprias turmas, e o ranking do aluno mostra só colegas da mesma escola. Isso foi testado com uma segunda escola de verdade.", None),
("Que dados do aluno vocês guardam?",
 "O mínimo: nome, turma, foto (se a escola quiser usar carteirinha), presença, pontos dos jogos e notas. O aluno não precisa de e-mail nem de CPF. Ele entra com um código e um PIN.", None),
("Alunos são menores de idade. Como fica a LGPD?",
 "A plataforma tem termos de uso e política de privacidade, o aceite fica registrado no cadastro do professor e da escola, e existe um modelo de autorização dos pais para imprimir. A foto só é usada dentro da plataforma.",
 "Seja honesto: o texto dos termos é uma base e ainda vai passar por um advogado. Isso já está nos próximos passos."),
("E se o servidor quebrar ou alguém apagar tudo?",
 "Todo dia, de madrugada, é feito backup de todos os bancos. A cópia fica no servidor e também no Google Drive por 30 dias. Uma vez por semana o sistema testa sozinho se o backup consegue ser restaurado. Já recuperamos dados de alunos apagados por engano usando esse método.", None),
("O aluno pode descobrir a senha de outro?",
 "O aluno entra com código e PIN, e depois de várias tentativas erradas o acesso é bloqueado por um tempo. Isso impede que alguém fique tentando adivinhar.", None),
("O que ainda falta melhorar na segurança?",
 "Quatro pontos já estão planejados: criptografar os backups na nuvem, ter um segundo servidor de banco de dados, revisar os termos com advogado e criar um registro de quem acessou o quê (auditoria).",
 "Mostrar o que falta passa confiança. Ninguém espera um sistema perfeito, esperam um plano."),
("Quem tem acesso ao servidor?",
 "Só o administrador, por chave de acesso (SSH), não por senha simples. As chaves secretas dos sistemas ficam fora do código, em arquivo protegido no servidor.", None),
]),
("3. Pedagógicas", [
("Como a plataforma ajuda o aluno a aprender de verdade?",
 "O aluno aprende jogando e recebe resposta na hora. Cada acerto vale pontos (XP), ele sobe de nível e vê o próprio progresso. O professor acompanha quem está ficando para trás pelo painel de desempenho, antes do fim do bimestre.", None),
("Tem resultado comprovado?",
 "Está em uso real no CEITEC com 241 alunos ligados, mais de 570 alunos com resultado de prova corrigida, média 7,8, 106 atividades criadas e 66 salas ao vivo. Usamos em gincanas, campeonatos e na Grande Final de outubro.",
 "Se puder, leve uma fala ou foto de aluno ou professor usando."),
("Segue a BNCC? Serve para outras disciplinas?",
 "Os conteúdos são criados pelo professor, então servem para qualquer disciplina. A IA ajuda a montar atividades a partir do tema e da série. Também tem trilhas prontas, como preparação para o SPAECE e informática.", None),
("O professor precisa saber tecnologia?",
 "Não. Eu mesmo não sou programador de formação. O professor cria a turma, imprime os PINs e escolhe o jogo. Tudo é em português, com botões grandes e passo a passo.", None),
("E se o aluno não tiver celular?",
 "Os jogos funcionam por equipe: um tablet ou celular por grupo, com o resultado no telão da sala. Também há atividades no papel com o placar na plataforma.", None),
]),
("4. Negócio e startup", [
("Como a plataforma ganha dinheiro?",
 "Plano Pro do professor (R$ 24,99 por mês ou R$ 49,99 por ano), plano por escola liberado por período e formação de professores. O aluno é sempre gratuito.", None),
("Quem são os concorrentes? Qual o diferencial?",
 "Existem plataformas de quiz e de gestão escolar separadas. O diferencial da ITA é juntar as duas coisas: gestão da turma, presença, correção de prova, IA e jogos ao vivo no mesmo lugar, feita dentro de uma escola pública do Ceará, com preço pensado para essa realidade.", None),
("Quem é o cliente: o professor, a escola ou a Secretaria?",
 "Os três. O professor pode assinar sozinho, a escola assina para todos os professores e, no futuro, a Secretaria pode contratar para a rede. Começar por escolas parceiras ajuda a mostrar resultado para a Secretaria.", None),
("Já tem cliente pagando?",
 "A plataforma está pronta para receber escolas: cadastro aberto no site e ativação do plano feita por nós. O próximo passo é o piloto com três escolas parceiras.",
 "Responda com o número real do dia da apresentação."),
("De quem é a propriedade da plataforma?",
 "A plataforma é da ITA Tecnologia Educacional. O CEITEC é a escola onde ela foi testada e validada.",
 "Se surgir dúvida jurídica sobre uso em escola pública, diga que isso será tratado na formalização da startup."),
("O que vocês precisam agora?",
 "Três coisas: escolas parceiras para o piloto, apoio para formalizar a empresa (incubadora, mentoria) e, mais adiante, investimento para montar uma pequena equipe técnica e comercial.", None),
("Quais os planos para os próximos 12 meses?",
 "Primeiro semestre: piloto com três escolas e melhorias de segurança. Segundo semestre: formalizar a empresa, buscar incubação e abrir para mais escolas da região.", None),
]),
("5. Perguntas difíceis e como responder", [
("\"Isso não é só mais um Kahoot?\"",
 "Não. O quiz é só uma parte. A ITA cuida também da turma, da presença, da carteirinha, da correção de provas, do desempenho e da IA. E tudo conversa entre si.", None),
("\"Você consegue sustentar isso sozinho?\"",
 "Até aqui consegui, porque usei inteligência artificial como assistente de programação. Para crescer, preciso de equipe, e é por isso que estou apresentando como startup.", None),
("\"E se a IA errar uma questão?\"",
 "O professor sempre revisa e pode editar antes de usar. A IA sugere, o professor decide.", None),
("\"E se cair a internet no meio da aula?\"",
 "Os dados ficam salvos no servidor. Quando a internet volta, o aluno entra de novo e continua. O professor também pode seguir com a atividade no papel e lançar o placar depois.", None),
]),
]

def rodape(c, d):
    c.saveState()
    c.setFillColor(OURO); c.rect(0, A4[1] - 6, A4[0], 6, fill=1, stroke=0)
    c.setFont("Helvetica", 8); c.setFillColor(CINZA)
    c.drawString(18 * mm, 10 * mm, "ITA Tecnologia Educacional · Perguntas e respostas da apresentação")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, str(d.page))
    c.restoreState()

def montar(saida):
    d = BaseDocTemplate(saida, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=18 * mm, bottomMargin=18 * mm,
                        title="ITA: perguntas e respostas da apresentação")
    d.addPageTemplates([PageTemplate(frames=[Frame(d.leftMargin, d.bottomMargin, d.width, d.height)], onPage=rodape)])
    h = [Paragraph("Perguntas e respostas", st["h1"]),
         Paragraph("Possíveis perguntas da equipe de Tecnologia e Empreendedorismo durante a apresentação da ITA, com respostas simples e verdadeiras. As notas em itálico são dicas só para você.", st["sub"])]
    n = 0
    for titulo, perguntas in BLOCOS:
        faixa = Table([[Paragraph(titulo.upper(), st["bloco"])]], colWidths=[d.width])
        faixa.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), AZUL), ("LEFTPADDING", (0, 0), (-1, -1), 8),
                                   ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
        h += [Spacer(1, 8)]
        primeira = True
        for q, r, dica in perguntas:
            n += 1
            corpo = [Paragraph(f"{n}. {q}", st["q"]), Paragraph(r, st["r"])]
            if dica: corpo.append(Paragraph("Dica: " + dica, st["dica"]))
            caixa = Table([[corpo]], colWidths=[d.width])
            caixa.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), FUNDO), ("LINEBEFORE", (0, 0), (0, -1), 3, OURO),
                                       ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                                       ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
            h += [KeepTogether(([faixa, Spacer(1, 8)] if primeira else []) + [caixa]), Spacer(1, 6)]
            primeira = False
    d.build(h)
    print(n, "perguntas")

if __name__ == "__main__":
    import os
    montar(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ITA_Perguntas_e_Respostas.pdf"))
