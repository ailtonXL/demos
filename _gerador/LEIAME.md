# Gerador de demos

- `template-<nicho>.html`: modelo por nicho (placeholders `{{...}}`). Crie um novo modelo por nicho, com identidade própria (skill frontend-design).
- `leads.json`: dados públicos de cada lead (nome, endereço, horários, nota no Google, serviços, tema, fotos).
- `gerar.py`: gera `/<slug>/index.html` na raiz do repositório para cada lead.
- Fotos: Unsplash (licença livre), sempre marcadas como "Foto ilustrativa".
- Cada demo publicado: https://ailtonxl.github.io/demos/<slug>/
- Para não mexer nos demos antigos, gere só os novos: `python gerar.py slug1 slug2`.
- Serviços podem ter um terceiro item, o preço. Use só valores públicos e informe a fonte e a data em `nota_servicos`. Hoje, só o tema `hans` tem estilo para o preço.
- Modelos: `barbearia` (padrão), `ortodontia`, `odonto` e `implante`. Escolha com o campo `modelo` em `leads.json`.
- Barbearias: cada tema tem um CSS em `temas/<theme>.css` e uma ideia visual própria. Crie um tema para cada cliente, sem copiar outro.
- `secoes` define a ordem dos blocos: `hero`, `servicos`, `sobre`, `foto`, `visite` (ou `unidades`, para duas unidades) e `final`. `foto` usa uma imagem de `IMG`, em `gerar.py`; `arte` usa um SVG da pasta `temas`.
- Desenhos com `<use>`: o CSS da página não alcança as cópias por seletores como `.pai .filho`. Use propriedades herdadas ou variáveis CSS.
- Animações: cada demo tem uma ideia própria. Nas barbearias, ela fica no fim do CSS do tema; nos dentistas, no modelo. Coloque tudo dentro de `@media (prefers-reduced-motion:no-preference)`, sem loop infinito e sem esconder textos.
- Para animar só quando a seção aparecer, use `data-anima` no HTML e comece o seletor por `.espera` (exemplo: `.servicos.espera li`). `movimento.html` cuida do resto. Sem JavaScript, a seção aparece parada e completa.
- Salões, nail e lash não usam o gerador. Edite o `index.html` de cada demo, que já traz uma cópia do script de `movimento.html`.
- Campos opcionais: `h1`, `cta`, `cta_link`, `wa_link`, `sem_whatsapp`, `unidade1`, `unidade2`, `arte`, `foto`, `registro` e `noindex`. Use `noindex: true` em todo demo novo.
- Prévia do link: depois de gerar ou editar um demo, rode `python compartilhar.py slug` com o servidor local na porta 8765. Ele cria `og.jpg` (a imagem que aparece no WhatsApp e no Instagram) e `favicon.svg`, e põe as tags no `<head>`. Demo novo precisa de uma linha em `MARCAS` com as cores do ícone.
- Dentistas: sem fotos de pacientes, depoimentos ou promessa de resultado. Confirme nome e CRO antes de publicar o site do cliente.
