import React, { useState, useEffect } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import api from '../api'

const DJANGO_URL = import.meta.env.VITE_DJANGO_URL || 'https://itagamificaedu.pythonanywhere.com'

/**
 * Navega para uma página Django protegida.
 * Usa fetch direto com a URL /api/ (Django), independente do VITE_API_URL que aponta para /node-api/.
 * O JWT é lido do localStorage e enviado no header Authorization.
 */
async function navegarDjango(url) {
  try {
    const token = localStorage.getItem('token')
    if (token) {
      await fetch('/api/auth/set-session/', {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json',
        },
        credentials: 'same-origin',
      })
    }
  } catch (_) {}
  window.location.href = url
}

// itaAdmin: true  →  item visível APENAS para o dono da plataforma (perfil ita_admin)
const SECOES_ESTATICAS = [
  {
    titulo: 'ESCOLA',
    itens: [
      { path: '/dashboard',          label: 'Dashboard Geral',        icon: '🏠' },
      { path: '/agenda',             label: 'Agenda & Avisos',        icon: '📋' },
      { path: '/scanner',            label: 'Scanner de Presença',    icon: '📷' },
      { path: '/scanner/portal',     label: 'Scanner Game Aluno',      icon: '📲' },
      { path: '/saida-sala',         label: 'Saída de Sala (Scanner)', icon: '🚪' },
      { path: '/saida-sala/painel', label: 'Saída de Sala (Painel)',  icon: '📊' },
      { path: '/almoco/scanner',     label: 'Scanner de Almoço',      icon: '🍽️' },
      { path: '/almoco/relatorio',   label: 'Relatório de Almoço',    icon: '📋' },
      { path: '/usuarios',           label: 'Gerenciar Usuários',     icon: '🔑' },
      { path: '/atividade-usuarios', label: 'Atividade dos Usuários', icon: '📡', itaAdmin: true },
      { path: '/comunicacao-pais',   label: 'Comunicação com Pais',   icon: '📢' },
      { path: '/calendario',         label: 'Calendário Escolar',     icon: '📅' },
    ]
  },
  {
    titulo: 'ALUNOS',
    itens: [
      { path: '/turmas',       label: 'Turmas e Alunos',  icon: '👥' },
      { path: '/alunos/novo',  label: 'Cadastrar Aluno',  icon: '➕' },
      { path: '/justificativas', label: 'Justificativas', icon: '📋' },
    ]
  },
  {
    titulo: 'PROFESSORES',
    itens: [
      { path: '/professores', label: 'Professores', icon: '👨‍🏫' },
    ]
  },
  {
    titulo: 'ATIVIDADES PRESENCIAIS',
    itens: [
      { path: '/quiz',           label: 'Quiz Interativo',  icon: '🎯', pausado: true },
      { path: '/cabo-de-guerra', label: 'Cabo de Guerra',   icon: '🪢', pausado: true },
      { href: '/cabo-de-guerra.html', label: 'Batalha de Calculadoras', icon: '🧮', pausado: true },
      { href: '/cabo-de-guerra-online.html', label: 'Batalha Online 🔥', icon: '🪢', pausado: true },
    ]
  },
  {
    titulo: 'PEDAGÓGICO',
    itens: [
      { path: '/corretor-resultados', label: 'Resultados Corretor de Provas',   icon: '📋' },
      { path: '/avaliacoes',          label: 'Avaliações da Plataforma',        icon: '📝', pausado: true },
      { href: '/quiz-copa/',   label: 'Copa do Saber',        icon: '⚽', pausado: true },
      { path: '/desempenho', label: 'Desempenho Acadêmico', icon: '📊' },
      { path: '/diagnostico',         label: 'Diagnóstico por Disciplina',      icon: '🔬' },
      { path: '/ocorrencias',         label: 'Ocorrências',                     icon: '⚠️' },
      { path: '/professor-game',      label: 'Professor Game',                  icon: '🏆' },
      { path: '/educacao-inclusiva',  label: 'Educação Inclusiva',              icon: '♿' },
    ]
  },
  {
    titulo: '⚽ LIGA JOVEM 2026',
    itens: [
      { path: '/cubo-magico', label: 'Campeonato Cubo Mágico',  icon: '🧩', pausado: true },
    ]
  },
  {
    titulo: 'MÓDULOS EXTRAS',
    itens: [
      { path: '/sala-maker',               label: 'Sala Maker',                icon: '🔧' },
      { path: '/empreendedorismo-digital', label: 'Empreendedorismo Digital',  icon: '💼' },
      { path: '/mobile-tracker', label: 'Rastreador de Celular', icon: '📍', pausado: true },
    ]
  },
  {
    titulo: 'EVENTOS',
    itens: [
      { onClick: () => navegarDjango('/desafio/admin/'), label: 'Dia do Desafio 🏆', icon: '🚴' },
      { onClick: () => navegarDjango('/desafio/'),       label: 'Inscrição Pública',  icon: '📋' },
    ]
  },
  {
    titulo: 'RELATÓRIOS',
    itens: [
      { path: '/relatorios',    label: 'Relatórios Gerais',     icon: '📈' },
      { path: '/planos',        label: 'Planos de Assinatura',  icon: '💳', pausado: true },
      { path: '/minha-licenca', label: 'Minha Licença',         icon: '🔐', pausado: true },
    ]
  },
]

export default function Navbar() {
  const location = useLocation()
  const navigate = useNavigate()
  const [aberto, setAberto] = useState(false)
  const [naoLidos, setNaoLidos] = useState(0)
  const usuario = JSON.parse(localStorage.getItem('usuario') || '{}')

  // Busca contagem de avisos não lidos a cada 60 segundos
  useEffect(() => {
    const buscarNaoLidos = async () => {
      try {
        const { data } = await api.get('/agenda/nao-lidos')
        setNaoLidos(data.total || 0)
      } catch { setNaoLidos(0) }
    }
    buscarNaoLidos()
    const intervalo = setInterval(buscarNaoLidos, 60000)
    return () => clearInterval(intervalo)
  }, [])

  const corretorSsoUrl = () => {
    const params = new URLSearchParams({
      email: usuario.email || '',
      nome: usuario.nome || '',
      chave: 'gamificaedu_secreto_2026',
      next: '/home/',
    })
    return `https://correcaoonlineita.pythonanywhere.com/login-magico/?${params.toString()}`
  }

  function abrirUrl(url) {
    if (window.electronAPI?.isElectron) {
      window.electronAPI.openExternal(url)
    } else {
      window.open(url, '_blank')
    }
  }

  async function abrirItagame() {
    const janela = window.electronAPI?.isElectron ? null : window.open('about:blank', '_blank')

    try {
      const [{ data: turmas }, { data: alunos }] = await Promise.all([
        api.get('/turmas'),
        api.get('/alunos'),
      ])
      const turmasComAlunos = turmas.map(t => ({
        nome: t.nome,
        alunos: alunos
          .filter(a => a.turma_id === t.id || (a.turma_id == null && a.turma === t.nome))
          .map(a => ({ codigo: a.codigo, nome: a.nome })),
      }))
      await fetch('https://projetoitagame.pythonanywhere.com/api/sync-turmas/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          chave: 'gamificaedu_secreto_2026',
          professor_username: usuario.email || '',
          turmas: turmasComAlunos,
        }),
      })
    } catch (_) {}

    const params = new URLSearchParams({
      user: usuario.email || '',
      email: usuario.email || '',
      nome: usuario.nome || '',
      chave: 'gamificaedu_secreto_2026',
      tipo: 'professor',
    })
    const url = `https://projetoitagame.pythonanywhere.com/login-magico/?${params}`
    if (janela) janela.location.href = url
    else abrirUrl(url)
  }

  async function abrirMestre() {
    const janela = window.electronAPI?.isElectron ? null : window.open('about:blank', '_blank')
    let cod = usuario.codigo_mestre
    if (!cod) {
      try {
        const { data } = await api.get('/professores/eu')
        cod = data?.codigo_mestre
        if (cod) {
          localStorage.setItem('usuario', JSON.stringify({ ...usuario, codigo_mestre: cod }))
        }
      } catch (_) {}
    }
    const url = cod ? `/mestre?code=${cod}` : '/mestre'
    if (janela) janela.location.href = url
    else abrirUrl(url)
  }

  async function abrirCorretor() {
    const janela = window.electronAPI?.isElectron ? null : window.open('about:blank', '_blank')

    try {
      const { data: alunos } = await api.get('/alunos')
      await fetch('https://correcaoonlineita.pythonanywhere.com/api/sync-alunos/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          chave: 'gamificaedu_secreto_2026',
          email: usuario.email || '',
          alunos: alunos.map(a => ({ nome: a.nome, turma: a.turma || a.turma_nome || '', codigo: a.codigo || '' })),
        }),
      })
    } catch (_) {}

    const url = corretorSsoUrl()
    if (janela) janela.location.href = url
    else abrirUrl(url)
  }

  const isProfessor  = usuario.perfil === 'professor'
  const isItaAdmin   = usuario.perfil === 'ita_admin'
  const isLigaJovem  = usuario.perfil === 'liga_jovem'

  const secoesTodas = isLigaJovem
    ? [
        {
          titulo: '⚽ DESAFIO LIGA JOVEM 2026',
          itens: [
            { path: '/dashboard',      label: 'Início',                  icon: '🏠' },
            { path: '/scanner',        label: 'Scanner de Presença',     icon: '📷' },
            { path: '/scanner/portal', label: 'Scanner Game Aluno',      icon: '📲' },
            { path: '/turmas',         label: 'Turmas e Alunos',         icon: '👥' },
          ]
        },
        {
          titulo: 'FERRAMENTAS',
          itens: [
            { path: '/quiz',           label: 'Quiz Interativo',         icon: '🎯', pausado: true },
            { path: '/quiz/novo',      label: 'Criar Quiz',              icon: '➕', pausado: true },
            { path: '/avaliacoes',     label: 'Avaliações',              icon: '📝', pausado: true },
            { path: '/avaliacoes/nova',label: 'Criar Avaliação',         icon: '➕', pausado: true },
            { href: '/quiz-copa/',     label: 'Copa do Saber',           icon: '⚽', pausado: true },
          ]
        },
        {
          titulo: 'CEITEC GAME',
          itens: [
            { path: '/itagame',      label: 'ItagGame — Painel',       icon: '🎮' },
            { path: '/cubo-magico',  label: 'Campeonato Cubo Mágico',  icon: '🧩', pausado: true },
          ]
        },
      ]
    : isProfessor
    ? [
        {
          titulo: 'MINHAS TURMAS',
          itens: [
            { path: '/dashboard',         label: 'Painel do Professor',      icon: '🏫' },
            { path: '/scanner',           label: 'Scanner de Presença',      icon: '📷' },
            { path: '/saida-sala',        label: 'Saída de Sala (Scanner)',  icon: '🚪' },
            { path: '/saida-sala/painel', label: 'Saída de Sala (Painel)',   icon: '📊' },
            { path: '/justificativas',    label: 'Justificativas',           icon: '📋' },
            { path: '/comunicacao-pais',  label: 'Comunicação com Pais',     icon: '📢' },
            { path: '/calendario',        label: 'Calendário Escolar',       icon: '📅' },
          ]
        },
        {
          titulo: 'ATIVIDADES PRESENCIAIS',
          itens: [
            { path: '/quiz',           label: 'Quiz Interativo',  icon: '🎯', pausado: true },
            { path: '/cabo-de-guerra', label: 'Cabo de Guerra',   icon: '🪢', pausado: true },
            { href: '/cabo-de-guerra.html', label: 'Batalha de Calculadoras', icon: '🧮', pausado: true },
            { href: '/cabo-de-guerra-online.html', label: 'Batalha Online 🔥', icon: '🪢', pausado: true },
          ]
        },
        {
          titulo: 'PEDAGÓGICO',
          itens: [
            { path: '/corretor-resultados', label: 'Resultados Corretor',       icon: '📋' },
            { path: '/avaliacoes',          label: 'Avaliações da Plataforma',  icon: '📝', pausado: true },
            { href: '/quiz-copa/',   label: 'Copa do Saber',        icon: '⚽', pausado: true },
            { path: '/diagnostico',         label: 'Diagnóstico por Disciplina',icon: '🔬' },
            { path: '/ocorrencias',         label: 'Ocorrências',               icon: '⚠️' },
            { path: '/professor-game',      label: 'Professor Game',            icon: '🏆' },
            { path: '/educacao-inclusiva',  label: 'Educação Inclusiva',        icon: '♿' },
          ]
        },
        {
          titulo: 'GAMIFICAÇÃO',
          itens: [
            { path: '/itagame',      label: 'ItagGame — Painel',       icon: '🎮' },
            { href: '/quiz-copa/',   label: 'Copa do Saber',           icon: '⚽', pausado: true },
            { path: '/cubo-magico',  label: 'Campeonato Cubo Mágico',  icon: '🧩', pausado: true },
            { path: '/divisao-equipes', label: 'Divisão de Equipes',   icon: '🎲' },
          ]
        },
        {
          titulo: 'MÓDULOS EXTRAS',
          itens: [
            { path: '/sala-maker',               label: 'Sala Maker',               icon: '🔬' },
            { path: '/empreendedorismo-digital',  label: 'Empreendedorismo Digital', icon: '💼' },
          ]
        },
        {
          titulo: 'EVENTOS',
          itens: [
            { onClick: () => navegarDjango('/desafio/'), label: 'Dia do Desafio 🏆', icon: '🚴' },
          ]
        },
        {
          titulo: 'FERRAMENTAS ITA',
          itens: [
            { onClick: abrirMestre,   label: 'Horário do Dia',   icon: '📅' },
            { onClick: abrirCorretor, label: 'Corretor de Provas', icon: '✅' },
            { href: '/bolao/',        label: 'Bolão da Copa 2026', icon: '🏆', pausado: true },
          ]
        }
      ]
    : [
        // Filtra itens marcados com itaAdmin:true — só o dono da plataforma vê
        ...SECOES_ESTATICAS.map(secao => ({
          ...secao,
          itens: secao.itens.filter(item => !item.itaAdmin || isItaAdmin)
        })),
        {
          titulo: 'FERRAMENTAS ITA',
          itens: [
            { onClick: () => abrirUrl('/mestre?code=ADMIN-MASTER'), label: 'Horário do Dia', icon: '📅' },
            { path: '/itagame',         label: 'ItagGame — Painel',  icon: '🎮' },
            { onClick: abrirCorretor,   label: 'Corretor de Provas', icon: '📋' },
            { path: '/divisao-equipes', label: 'Divisão de Equipes', icon: '🎲' },
          ]
        },
      ]

  // Etapa 1 da unificação (10/12/2026): módulos parados ficam escondidos do menu,
  // sem apagar telas nem dados. Para voltar, basta tirar o "pausado: true" do item.
  const secoes = secoesTodas
    .map(secao => ({ ...secao, itens: secao.itens.filter(item => !item.pausado) }))
    .filter(secao => secao.itens.length > 0)

  function sair() {
    localStorage.removeItem('token')
    localStorage.removeItem('usuario')
    navigate('/login')
  }

  const isAtivo = (path) => location.pathname === path || location.pathname.startsWith(path + '/')

  return (
    <>
      {/* Mobile top bar */}
      <div className="lg:hidden fixed top-0 left-0 right-0 z-50 bg-primary text-white flex items-center justify-between px-4 h-14 shadow-md">
        <div>
          <span className="font-bold text-secondary text-sm">ITA</span>
          <span className="font-bold text-white text-xs ml-1">TECNOLOGIA</span>
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
          {/* Sino de notificações — mobile */}
          <button
            onClick={() => { setAberto(false); navigate('/agenda') }}
            style={{ position: 'relative', background: 'none', border: 'none', cursor: 'pointer', padding: 4 }}
          >
            <span style={{ fontSize: 20 }}>🔔</span>
            {naoLidos > 0 && (
              <span style={{
                position: 'absolute', top: 0, right: 0,
                background: '#EF4444', color: '#fff',
                borderRadius: 999, fontSize: 9, fontWeight: 700,
                minWidth: 14, height: 14, display: 'flex', alignItems: 'center', justifyContent: 'center',
                padding: '0 3px', lineHeight: 1,
              }}>
                {naoLidos > 9 ? '9+' : naoLidos}
              </span>
            )}
          </button>
          <button onClick={() => setAberto(!aberto)} className="text-xl p-1">☰</button>
        </div>
      </div>

      {/* Sidebar */}
      <aside className={`fixed top-0 left-0 h-full w-64 bg-primary text-white z-40 flex flex-col transition-transform duration-300 shadow-2xl
        ${aberto ? 'translate-x-0' : '-translate-x-full'} lg:translate-x-0`}>

        {/* Logo */}
        <div className="p-5 border-b border-white/10">
          <div className="flex items-center gap-3">
            <div className="w-9 h-9 rounded-xl bg-secondary flex items-center justify-center flex-shrink-0">
              <span className="text-lg">🎓</span>
            </div>
            <div>
              <div className="text-secondary font-black text-sm leading-tight">ITA TECNOLOGIA</div>
              <div className="text-white/60 text-xs leading-tight">EDUCACIONAL</div>
            </div>
          </div>
        </div>

        {/* Usuário + sino */}
        <div className="px-4 py-2.5 border-b border-white/10 flex items-center gap-2">
          <div className="w-7 h-7 rounded-full bg-white/20 flex items-center justify-center text-sm flex-shrink-0">👤</div>
          <div className="min-w-0 flex-1">
            <p className="text-sm font-medium truncate">{usuario.nome}</p>
            <p className="text-white/50 text-xs capitalize">{usuario.perfil}</p>
          </div>
          {/* Sino de notificações — sidebar desktop */}
          <button
            onClick={() => { setAberto(false); navigate('/agenda') }}
            style={{ position: 'relative', background: 'rgba(255,255,255,.1)', border: 'none', cursor: 'pointer', padding: '5px 7px', borderRadius: 8, flexShrink: 0 }}
            title="Agenda & Avisos"
          >
            <span style={{ fontSize: 16 }}>🔔</span>
            {naoLidos > 0 && (
              <span style={{
                position: 'absolute', top: 0, right: 0,
                background: '#EF4444', color: '#fff',
                borderRadius: 999, fontSize: 9, fontWeight: 700,
                minWidth: 14, height: 14, display: 'flex', alignItems: 'center', justifyContent: 'center',
                padding: '0 3px', lineHeight: 1,
              }}>
                {naoLidos > 9 ? '9+' : naoLidos}
              </span>
            )}
          </button>
        </div>

        {/* Menu com scroll */}
        <nav className="flex-1 overflow-y-auto py-2">
          {secoes.map(secao => (
            <div key={secao.titulo} className="mb-1">
              <p className="text-white/30 text-xs font-bold tracking-widest px-4 py-2">{secao.titulo}</p>
              {secao.itens.map(item => (
                item.onClick ? (
                  <button
                    key={item.label}
                    onClick={() => { setAberto(false); item.onClick() }}
                    className="w-full flex items-center gap-2.5 px-4 py-2 text-sm transition-colors mx-2 rounded-lg text-white/70 hover:bg-white/8 hover:text-white"
                    style={{ width: 'calc(100% - 16px)' }}
                  >
                    <span className="text-base w-5 flex-shrink-0">{item.icon}</span>
                    <span className="truncate">{item.label}</span>
                    <span className="ml-auto text-white/30 text-xs">↗</span>
                  </button>
                ) : secao.externo || item.href ? (
                  <a
                    key={item.href || item.label}
                    href={item.href}
                    target="_blank"
                    rel="noopener noreferrer"
                    onClick={() => setAberto(false)}
                    className="flex items-center gap-2.5 px-4 py-2 text-sm transition-colors mx-2 rounded-lg text-white/70 hover:bg-white/8 hover:text-white"
                  >
                    <span className="text-base w-5 flex-shrink-0">{item.icon}</span>
                    <span className="truncate">{item.label}</span>
                    <span className="ml-auto text-white/30 text-xs">↗</span>
                  </a>
                ) : (
                  <Link
                    key={item.path}
                    to={item.path}
                    onClick={() => setAberto(false)}
                    className={`flex items-center gap-2.5 px-4 py-2 text-sm transition-colors mx-2 rounded-lg
                      ${isAtivo(item.path)
                        ? 'bg-secondary/20 text-secondary font-semibold border-l-2 border-secondary'
                        : 'text-white/70 hover:bg-white/8 hover:text-white'}`}
                  >
                    <span className="text-base w-5 flex-shrink-0">{item.icon}</span>
                    <span className="truncate">{item.label}</span>
                  </Link>
                )
              ))}
            </div>
          ))}
        </nav>

        {/* Sair */}
        <div className="p-3 border-t border-white/10">
          <button onClick={sair} className="w-full flex items-center gap-2 px-3 py-2 rounded-lg text-sm text-white/60 hover:bg-white/10 hover:text-white transition-colors">
            <span>🚪</span><span>Sair do Sistema</span>
          </button>
        </div>
      </aside>

      {aberto && <div className="lg:hidden fixed inset-0 bg-black/50 z-30" onClick={() => setAberto(false)} />}
    </>
  )
}
