import React, { useEffect } from 'react'

// Site da empresa (etapa final da unificação, 10/12/2026).
// O itatecnologiaeducacional.tech passa a ser só a vitrine da ITA:
// professor e escola entram no ItaGame, aluno entra na Sala Alunos Conectados.
// O painel antigo continua em /login (link discreto no rodapé) para o que ainda mora aqui.

const ITAGAME = 'https://itagame.itatecnologiaeducacional.tech'
const SALA = 'https://salaalunosconectados.itatecnologiaeducacional.tech'
const WHATSAPP = 'https://wa.me/5588988411890?text=' + encodeURIComponent('Olá! Vi o site da ITA Tecnologia Educacional e quero saber mais.')

const PRODUTOS = [
  {
    icone: '🧠', cor: '#1e3a5f', nome: 'ItaGame', para: 'Para a escola e o professor',
    texto: 'Painel da coordenação e dos professores. Turmas e alunos, presença com carteirinha e QR code, atividades e provas criadas com inteligência artificial, correção de redação e relatórios da escola.',
    botao: 'Entrar no ItaGame', link: `${ITAGAME}/login`,
  },
  {
    icone: '🎮', cor: '#f5a623', nome: 'Sala Alunos Conectados', para: 'Para o aluno',
    texto: 'Onde o aluno entra só com o código dele, faz as atividades, joga, ganha XP e acompanha o ranking da turma. O professor abre os jogos ao vivo na lousa com um clique.',
    botao: 'Entrar na Sala', link: SALA,
  },
  {
    icone: '🎓', cor: '#27ae60', nome: 'Formação de professores', para: 'Cursos e oficinas',
    texto: 'Formação em inteligência artificial aplicada à educação, robótica, cultura maker e tecnologia em sala de aula, com certificado e prática do primeiro ao último encontro.',
    botao: 'Ver a formação', link: `${ITAGAME}/formacao-ia`,
  },
]

const NUMEROS = [
  { valor: '3', rotulo: 'plataformas integradas em um só login' },
  { valor: '100+', rotulo: 'jogos e atividades para o aluno' },
  { valor: 'IA', rotulo: 'para criar atividades e corrigir redações' },
  { valor: 'LGPD', rotulo: 'cada escola com os dados separados' },
]

export default function SiteEmpresa() {
  useEffect(() => { document.title = 'ITA Tecnologia Educacional · Itapipoca/CE' }, [])
  return (
    <div className="min-h-screen bg-[#f0f4f8] text-slate-800" style={{ fontFamily: "'Exo 2', system-ui, sans-serif" }}>
      <style>{`@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Exo+2:wght@400;600;700;900&display=swap'); .orb{font-family:'Orbitron',sans-serif}`}</style>

      {/* Topo */}
      <header className="sticky top-0 z-20 bg-[#1e3a5f]/95 backdrop-blur">
        <div className="mx-auto flex max-w-6xl items-center justify-between gap-4 px-5 py-3">
          <a href="/" className="flex items-center gap-3">
            <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-[#f5a623] text-xl">⚙️</span>
            <span className="leading-tight">
              <span className="orb block text-sm font-black tracking-widest text-white">ITA TECNOLOGIA</span>
              <span className="orb block text-[10px] tracking-[0.3em] text-[#f5a623]">EDUCACIONAL</span>
            </span>
          </a>
          <nav className="hidden items-center gap-6 text-sm font-semibold text-white/80 md:flex">
            <a href="#produtos" className="hover:text-white">Produtos</a>
            <a href="#escolas" className="hover:text-white">Para escolas</a>
            <a href="#contato" className="hover:text-white">Contato</a>
          </nav>
          <div className="flex gap-2">
            <a href={SALA} className="hidden rounded-lg border border-white/30 px-3 py-2 text-xs font-bold text-white hover:bg-white/10 sm:block">Sou aluno</a>
            <a href={`${ITAGAME}/login`} className="rounded-lg bg-[#f5a623] px-4 py-2 text-xs font-extrabold text-white hover:brightness-110">Entrar</a>
          </div>
        </div>
      </header>

      {/* Abertura */}
      <section className="relative overflow-hidden bg-gradient-to-br from-[#1e3a5f] via-[#1a3354] to-[#12263f] text-white">
        <div className="pointer-events-none absolute inset-0 opacity-[0.07]" style={{ backgroundImage: 'radial-gradient(circle at 1px 1px, #fff 1px, transparent 0)', backgroundSize: '28px 28px' }} />
        <div className="relative mx-auto grid max-w-6xl items-center gap-10 px-5 py-16 md:grid-cols-2 md:py-24">
          <div>
            <p className="orb text-xs font-bold tracking-[0.3em] text-[#f5a623]">ITAPIPOCA · CEARÁ</p>
            <h1 className="orb mt-4 text-3xl font-black leading-tight md:text-5xl">Tecnologia que coloca o aluno no centro da aula</h1>
            <p className="mt-5 text-justify text-lg text-white/80">
              A ITA cria plataformas e formações para escolas que querem aulas com jogos, inteligência artificial e robótica,
              sem complicar a vida do professor. Tudo em português, pensado para a realidade da escola pública.
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <a href={`${ITAGAME}/cadastro-escola`} className="rounded-xl bg-[#f5a623] px-6 py-3 font-extrabold text-white shadow-lg hover:brightness-110">Cadastrar minha escola</a>
              <a href="#produtos" className="rounded-xl border border-white/30 px-6 py-3 font-bold text-white hover:bg-white/10">Conhecer os produtos</a>
            </div>
          </div>
          <div className="grid grid-cols-2 gap-4">
            {NUMEROS.map((n) => (
              <div key={n.rotulo} className="rounded-2xl border border-white/10 bg-white/5 p-5 backdrop-blur">
                <p className="orb text-3xl font-black text-[#f5a623]">{n.valor}</p>
                <p className="mt-1 text-sm text-white/75">{n.rotulo}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Produtos */}
      <section id="produtos" className="mx-auto max-w-6xl px-5 py-16">
        <p className="orb text-center text-xs font-bold tracking-[0.3em] text-[#f5a623]">PRODUTOS</p>
        <h2 className="orb mt-2 text-center text-2xl font-black text-[#1e3a5f] md:text-3xl">Um ecossistema, um login</h2>
        <div className="mt-10 grid gap-6 md:grid-cols-3">
          {PRODUTOS.map((p) => (
            <div key={p.nome} className="flex flex-col overflow-hidden rounded-2xl bg-white shadow-md ring-1 ring-black/5">
              <div className="h-2" style={{ background: p.cor }} />
              <div className="flex flex-1 flex-col p-6">
                <span className="flex h-12 w-12 items-center justify-center rounded-xl text-2xl" style={{ background: `${p.cor}1a` }}>{p.icone}</span>
                <h3 className="mt-4 text-xl font-black text-[#1e3a5f]">{p.nome}</h3>
                <p className="text-xs font-bold uppercase tracking-wider" style={{ color: p.cor }}>{p.para}</p>
                <p className="mt-3 flex-1 text-justify text-sm leading-relaxed text-slate-600">{p.texto}</p>
                <a href={p.link} className="mt-5 rounded-xl py-3 text-center text-sm font-extrabold text-white hover:brightness-110" style={{ background: p.cor }}>{p.botao} →</a>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Escolas */}
      <section id="escolas" className="bg-white">
        <div className="mx-auto grid max-w-6xl gap-10 px-5 py-16 md:grid-cols-2">
          <div>
            <p className="orb text-xs font-bold tracking-[0.3em] text-[#f5a623]">PARA ESCOLAS</p>
            <h2 className="orb mt-2 text-2xl font-black text-[#1e3a5f] md:text-3xl">Como a sua escola começa</h2>
            <p className="mt-4 text-justify text-slate-600">
              A coordenação cadastra a escola em poucos minutos. A nossa equipe conversa pelo WhatsApp, combina o plano e libera o
              acesso para a coordenação e para todos os professores. Os dados de cada escola ficam separados, seguindo a LGPD.
            </p>
            <a href={`${ITAGAME}/termos`} className="mt-3 inline-block text-sm font-semibold text-[#1e3a5f] underline">Termos de Uso e Política de Privacidade</a>
          </div>
          <ol className="space-y-4">
            {[
              ['Cadastro', 'A coordenação cria a conta da escola no ItaGame.'],
              ['Ativação', 'A ITA combina o plano e libera o acesso no mesmo dia.'],
              ['Turmas', 'Professores cadastram turmas e alunos uma vez só. A Sala recebe sozinha.'],
              ['Sala de aula', 'Alunos entram com o código, jogam, fazem atividades e ganham XP.'],
            ].map(([t, d], i) => (
              <li key={t} className="flex gap-4 rounded-2xl border-l-4 border-[#f5a623] bg-[#f8fafc] p-4">
                <span className="orb flex h-10 w-10 shrink-0 items-center justify-center rounded-full bg-[#1e3a5f] font-black text-white">{i + 1}</span>
                <span><b className="text-[#1e3a5f]">{t}</b><br /><span className="text-sm text-slate-600">{d}</span></span>
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* Contato */}
      <section id="contato" className="bg-gradient-to-r from-[#1e3a5f] to-[#12263f] text-white">
        <div className="mx-auto flex max-w-6xl flex-col items-center gap-5 px-5 py-14 text-center">
          <h2 className="orb text-2xl font-black md:text-3xl">Vamos levar isso para a sua escola?</h2>
          <p className="max-w-2xl text-white/75">Fale com a gente pelo WhatsApp. Respondemos rápido e mostramos tudo funcionando.</p>
          <div className="flex flex-wrap justify-center gap-3">
            <a href={WHATSAPP} target="_blank" rel="noopener noreferrer" className="rounded-xl bg-[#27ae60] px-6 py-3 font-extrabold text-white hover:brightness-110">💬 Falar no WhatsApp</a>
            <a href={`${ITAGAME}/cadastro-escola`} className="rounded-xl bg-[#f5a623] px-6 py-3 font-extrabold text-white hover:brightness-110">Cadastrar minha escola</a>
          </div>
        </div>
      </section>

      <footer className="bg-[#0d1b2e] py-6 text-center text-xs text-white/50">
        <p>ITA Tecnologia Educacional · Itapipoca, Ceará · {new Date().getFullYear()}</p>
        <p className="mt-2">
          <a href={`${ITAGAME}/termos`} className="hover:text-white">Privacidade</a> ·{' '}
          <a href="/login" className="hover:text-white">Área administrativa</a>
        </p>
      </footer>
    </div>
  )
}
