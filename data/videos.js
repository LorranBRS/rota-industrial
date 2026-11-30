/*
 * Vídeos das aulas hospedados no próprio site (assets/videos/).
 * Chave: curso → "<módulo>-<aula>" → { src, poster, duracao }.
 * Produção: producao-video/<curso-abrev>-<m>-<a>/ (HyperFrames + voz local).
 * Uma aula com "youtube" no data/aulas tem prioridade sobre este arquivo.
 */
window.ROTA_VIDEOS = {
  "fundamentos-eletricidade": {
    "1-1": { src: "assets/videos/fund-1-1.mp4", poster: "assets/videos/fund-1-1.jpg", duracao: "1:45" }
  }
};
