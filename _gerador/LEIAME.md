# Gerador de demos

- `template-<nicho>.html`: modelo por nicho (placeholders `{{...}}`). Crie um novo modelo por nicho, com identidade própria (skill frontend-design).
- `leads.json`: dados públicos de cada lead (nome, endereço, horários, nota no Google, serviços, tema, fotos).
- `gerar.py`: gera `/<slug>/index.html` na raiz do repositório para cada lead.
- Fotos: Unsplash (licença livre), sempre marcadas como "Foto ilustrativa".
- Cada demo publicado: https://ailtonxl.github.io/demos/<slug>/
- Para não mexer nos demos antigos, gere só os novos: `python gerar.py slug1 slug2`.
- Serviços podem ter um terceiro item, o preço. Use só valores públicos e informe a fonte e a data em `nota_servicos`. Hoje, só o tema `hans` tem estilo para o preço.
- Modelos: `barbearia` (padrão), `ortodontia`, `odonto` e `implante`. Escolha com o campo `modelo` em `leads.json`.
- Campos opcionais: `h1`, `cta`, `cta_link`, `wa_link`, `sem_whatsapp`, `unidade1`, `unidade2`, `registro` e `noindex`. Use `noindex: true` em todo demo novo.
- Dentistas: sem fotos de pacientes, depoimentos ou promessa de resultado. Confirme nome e CRO antes de publicar o site do cliente.
