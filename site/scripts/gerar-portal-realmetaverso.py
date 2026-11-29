#!/usr/bin/env python3
"""Gera a ponte pública de leitura com o Realmetaverso e sua entrada no início."""
from pathlib import Path
from html import escape
from urllib.parse import urlsplit
import json
import re

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
data = json.loads((DIST / 'dados/realmetaverso.json').read_text(encoding='utf-8'))
e = lambda value: escape(str(value), quote=True)
assert [p['id'] for p in data['paths']] == ['nexo', 'raiz', 'brasa', 'prisma', 'lumen']
assert [p['hqPage'] for p in data['paths']] == list(range(1, 6))
assert all(urlsplit(item['url']).netloc == 'aldenirfilho.github.io' and urlsplit(item['url']).path.startswith('/realmetaverso/') for item in data['routes'] + data['paths'])
assert all(re.fullmatch(r'#[0-9a-fA-F]{6}', p['color']) for p in data['paths'])
date_br = '/'.join(reversed(data['updatedAt'].split('-')))
brand = '<span class="brand-mark" aria-hidden="true">P<span>↗</span>D</span><span class="brand-name">PLANO D<small>360 X · SOBRAL–CEARÁ</small></span>'
route_cards = ''.join(f'''<article class="portal-route"><p class="eyebrow">ROTA {e(r['number'])}</p><h3>{e(r['title'])}</h3><p>{e(r['description'])}</p><a class="text-link" href="{e(r['url'])}" target="_blank" rel="noopener noreferrer">{e(r['label'])} ↗</a></article>''' for r in data['routes'])
paths = ''.join(f'''<article class="portal-path" id="{e(p['id'])}" tabindex="-1" style="--aura:{e(p['color'])}" aria-labelledby="path-{e(p['id'])}">
  <div class="portal-reading">
    <div class="portal-portrait"><img src="../assets/cavaleiros/{e(p['id'])}-card.webp" width="480" height="720" alt="Retrato ficcional de {e(p['name'])}, com armadura cósmica e aura flamejante" loading="lazy"></div>
    <header class="portal-path-heading"><p class="eyebrow">{e(p['name'])} · PONTE DE LEITURA</p><h3 id="path-{e(p['id'])}">{e(p['theme'])}</h3></header>
    <div class="portal-path-copy"><p>{e(p['description'])}</p><a class="text-link" href="{e(p['url'])}">Ler: {e(p['reading'])}</a>
      <nav class="portal-path-links" aria-label="Ficha e HQ de {e(p['name'])}">
        <a class="text-link" href="../cavaleiros/{e(p['id'])}.html">Abrir a ficha de {e(p['name'])}</a>
        <a class="text-link" href="../hq/#pagina-{p['hqPage']}">Página {p['hqPage']} ilustrada</a>
        <a class="text-link" href="../hq/texto.html#pagina-{p['hqPage']}">Página {p['hqPage']} em texto</a>
      </nav>
    </div>
  </div>
  <div class="portal-action"><p class="tiny-label">NA VIDA REAL</p><p>{e(p['action'])}</p><a class="text-link" href="{e(p['localHref'])}">{e(p['actionLabel'])} →</a></div>
</article>''' for p in data['paths'])
limits = ''.join(f'<li>{e(item)}</li>' for item in data['limits'])
html = f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#080d18">
<title>Realmetaverso · Do cosmos ao cuidado · PLANO D</title><meta name="description" content="Uma ponte entre os cinco cavaleiros do PLANO D e o Realmetaverso: histórias, fé com liberdade, inclusão neurodivergente e cuidado socioambiental.">
<link rel="canonical" href="https://plano-d-comunidade.aldenirmed.chatgpt.site/realmetaverso/">
<meta property="og:title" content="PLANO D × Realmetaverso · Do cosmos ao cuidado"><meta property="og:description" content="Cinco cavaleiros. Cinco caminhos para ler, refletir e cuidar."><meta property="og:type" content="website"><meta property="og:url" content="https://plano-d-comunidade.aldenirmed.chatgpt.site/realmetaverso/"><meta property="og:image" content="https://plano-d-comunidade.aldenirmed.chatgpt.site/assets/cavaleiros-plano-d.webp">
<link rel="icon" href="../assets/marca.svg" type="image/svg+xml"><link rel="stylesheet" href="../styles.css"><link rel="stylesheet" href="../realmetaverso.css"></head>
<body class="portal-page"><a class="skip-link" href="#conteudo">Ir para o conteúdo</a>
<header class="site-header"><div class="container header-inner"><a class="brand" href="../index.html" aria-label="PLANO D, início">{brand}</a><nav class="portal-nav" aria-label="Navegação do portal"><a href="#caminhos">Cinco caminhos ↓</a><a href="../hq/">Ler a HQ ↗</a><a href="../index.html#realmetaverso">← PLANO D</a></nav></div></header>
<main id="conteudo">
<section class="portal-hero" aria-labelledby="portal-title"><div class="container portal-hero-grid"><div><p class="eyebrow">PLANO D × REALMETAVERSO · PROJETO 360X</p><h1 id="portal-title">Do cosmos<br><em>ao cuidado.</em></h1><p class="portal-lead">A rebeldia de imaginar.<br>A coragem de fazer o bem.</p><p>Os cinco cavaleiros encontram no Realmetaverso caminhos de leitura sobre fé, liberdade, cooperação e cuidado com a vida. Explore esse universo e escolha um gesto possível para sua comunidade.</p><div class="portal-buttons"><a class="button button-primary" href="#caminhos">Escolha seu caminho ↓</a><a class="text-link" href="{e(data['source']['publicUrl'])}codice/" target="_blank" rel="noopener noreferrer">Entrar no Códice Vivo ↗</a></div><p class="portal-caption">Leitura pública e gratuita · Sem login para estes percursos</p></div><figure class="portal-team"><img src="../assets/cavaleiros-plano-d.webp" width="1536" height="1024" alt="Nexo, Raiz, Brasa, Prisma e Lúmen em motos cósmicas, com auras ciano, verde, laranja, violeta e dourada, diante da Terra" fetchpriority="high"><figcaption>Cinco luzes. Mundos de imaginação. Compromisso com a vida.</figcaption></figure></div></section>
<section class="section portal-routes-section" id="universo" aria-labelledby="routes-title"><div class="container"><div class="section-heading"><div><p class="eyebrow">UM UNIVERSO PARA PERCORRER</p><h2 id="routes-title">Abra uma porta.<br><em>Leia no seu ritmo.</em></h2></div><p class="portal-section-intro">O Realmetaverso é uma obra de ficção, filosofia e construção de mundos de Aldenir Rocha, no Projeto 360X. Estas portas levam às páginas públicas do próprio projeto.</p></div><div class="portal-routes">{route_cards}</div></div></section>
<section class="section" id="caminhos" aria-labelledby="paths-title"><div class="container"><div class="section-heading"><div><p class="eyebrow">A HISTÓRIA CONTINUA EM ESCOLHAS</p><h2 id="paths-title">Cinco chamas.<br><em>Cinco caminhos.</em></h2></div><p class="portal-section-intro">Cada conexão abaixo é uma sugestão de leitura. As histórias e os poderes dos cavaleiros continuam nas fichas e na HQ do PLANO D.</p></div><nav class="portal-path-index" aria-label="Escolher um cavaleiro">{''.join(f'<a href="#{e(p["id"])}" style="--aura:{e(p["color"])}">{e(p["name"])}</a>' for p in data['paths'])}</nav><div class="portal-paths">{paths}</div></div></section>
<section class="section portal-sources" id="fontes" aria-labelledby="sources-title"><div class="container portal-source-grid"><div><p class="eyebrow">IMAGINAÇÃO COM RESPONSABILIDADE</p><h2 id="sources-title">De onde vem<br><em>essa conexão.</em></h2><p>Conferência dos links e das páginas públicas em <time datetime="{e(data['updatedAt'])}">{e(date_br)}</time>. A seleção é editorial e recebe atualização manual.</p><div class="portal-buttons"><a class="text-link" href="{e(data['source']['repository'])}" target="_blank" rel="noopener noreferrer">Fonte pública no GitHub ↗</a><a class="text-link" href="../dados/realmetaverso.json">Ver fontes e percursos →</a></div></div><div><ul class="portal-limits">{limits}</ul><p class="portal-caption">Idealização dos projetos: {e(data['source']['author'])}. Seleção, redação desta ponte e preparação do site com assistência de IA.</p></div></div></section>
</main><footer class="site-footer"><div class="container footer-bottom"><p>PLANO D · Realmetaverso · Projeto 360X<br>Sobral, Ceará · Aldenir Rocha de Oliveira Filho</p><div><a href="../hq/">HQ de origem</a><a href="../index.html#doacoes">Causas e transparência</a><a href="../direitos.html">Direitos e privacidade</a></div></div></footer></body></html>
'''
(DIST / 'realmetaverso').mkdir(exist_ok=True)
(DIST / 'realmetaverso/index.html').write_text(html, encoding='utf-8')
section = '''<!-- portal-realmetaverso:inicio -->
    <section class="section portal-entry" id="realmetaverso" aria-labelledby="realmetaverso-title"><div class="container portal-entry-grid"><div><p class="eyebrow">NOVA CONEXÃO · PLANO D × REALMETAVERSO</p><h2 id="realmetaverso-title">A chama atravessa<br><em>outros mundos.</em></h2><p>Do cosmos ao cuidado: os cinco cavaleiros encontram o Códice Vivo do Realmetaverso. Histórias para imaginar, fé com liberdade e caminhos para cuidar da vida.</p><div class="portal-buttons"><a class="button button-primary" href="realmetaverso/">Explorar a conexão ↗</a><a class="text-link" href="https://aldenirfilho.github.io/realmetaverso/codice/" target="_blank" rel="noopener noreferrer">Ir ao Códice Vivo ↗</a></div><p class="portal-caption">Um encontro de leituras do Projeto 360X · Público e gratuito</p></div><div class="portal-signal"><span class="eyebrow">IMAGINAR → REFLETIR → AGIR</span><p>Fé que acolhe.<br>Diferenças que participam.<br>Vida que merece cuidado.</p><a class="text-link" href="realmetaverso/#caminhos">Encontre seu caminho com os cinco →</a></div></div></section>
    <!-- portal-realmetaverso:fim -->'''
index = DIST / 'index.html'
content = index.read_text(encoding='utf-8')
if '<!-- portal-realmetaverso:inicio -->' in content:
    content, count = re.subn(r'<!-- portal-realmetaverso:inicio -->.*?<!-- portal-realmetaverso:fim -->', lambda _: section, content, count=1, flags=re.S)
else:
    needle = '    <div class="principle-strip">'
    assert content.count(needle) == 1, 'Ponto de entrada do portal não encontrado.'
    content = content.replace(needle, '    ' + section + '\n' + needle, 1)
index.write_text(content, encoding='utf-8')
print('Portal Realmetaverso e entrada no início gerados: 4 rotas, 5 cavaleiros.')
