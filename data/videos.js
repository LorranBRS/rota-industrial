/*
 * Vídeos das aulas hospedados no próprio site (assets/videos/).
 * Chave: curso → "<módulo>-<aula>" → { src, poster, duracao }.
 * Produção: producao-video/<curso-abrev>-<m>-<a>/ (HyperFrames + VoiceStudio, perfil "Professora Rota Industrial").
 * Uma aula com "youtube" no data/aulas tem prioridade sobre este arquivo.
 */
window.ROTA_VIDEOS = {
  "fundamentos-eletricidade": {
    "1-1": { src: "assets/videos/fund-1-1.mp4?v=2", poster: "assets/videos/fund-1-1.jpg?v=2", duracao: "1:44" }
  }
};
