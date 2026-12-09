/*
  PREENCHA AQUI com os dados do cliente. Campo vazio = o item não aparece
  (ou mostra um aviso de "em breve"). Nunca preencha com dado inventado.
*/
window.PERFIL = {
  // Link de uma agenda online (Doctoralia, iClinic, Calendly...). Se preenchido, tem prioridade.
  agendaUrl: "",

  // WhatsApp com DDI + DDD, só números. Ex.: "5511999999999"
  whatsapp: "14706952325",
  mensagemWhatsapp: "Hi JB, I found your site. I'd like to book a detail.",

  // Usuário do Instagram, sem @
  instagram: "",

  // Identificação profissional. Saúde: nome completo e registro no conselho, ex.: "CRM-SP 000000"
  nomeCompleto: "",
  crm: "",

  // Temas das indicações (viram os filtros)
  temas: [
    { id: "skincare", nome: "Skincare" },
    { id: "saude", nome: "Saúde" },
    { id: "beleza", nome: "Beleza" },
    { id: "autocuidado", nome: "Autocuidado" }
  ],

  // Ex.: { categoria: "skincare", titulo: "Título", texto: "Por que indico.", link: "https://...", textoLink: "Ver mais" }
  indicacoes: []
};
