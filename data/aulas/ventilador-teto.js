/*
 * Aula especial: Ventilador de Teto (identificação e instalação).
 * Chave = "<módulo>-<aula>" (mesma ordem de data/cursos.js).
 * Texto original da Rota Industrial. As cores de fios e os bornes variam por fabricante: a aula ensina a conferir, não decora cores.
 */
window.ROTA_AULAS = window.ROTA_AULAS || {};
(function () {
  const fig = (nome, alt, legenda) =>
    '<figure class="diagrama"><img src="assets/img/diagramas/' + nome + '.svg" alt="' + alt + '" loading="lazy"><figcaption>' + legenda + "</figcaption></figure>";
  // fotos ilustrativas (geradas com IA no Gemini): servem de ilustração; a referência técnica são os diagramas
  const foto = (arq, alt, legenda) =>
    '<figure class="foto"><img src="assets/img/fotos/' + arq + '" alt="' + alt + '" loading="lazy" width="1280" height="720"><figcaption>' + legenda + " <em>(ilustração gerada por IA)</em></figcaption></figure>";

  window.ROTA_AULAS["ventilador-teto"] = {
    "1-1": {
      duracao: "15 min de leitura",
      texto: `
        ${foto("vent-capa.jpg", "Ventilador de teto com pás de madeira clara e luminária, instalado numa sala de estar", "Ventilador de teto com luminária: motor, pás e luz comandados por um controle de parede.")}

        <h2>Um serviço que aparece toda semana</h2>
        <p>Instalar ventilador de teto é um dos serviços mais pedidos ao eletricista residencial. Parece simples, mas tem três pontos em que muita gente erra:
        <strong>fixação</strong> (o ventilador vibra e pesa), <strong>ligação</strong> (o controle de parede tem vários fios) e <strong>identificação</strong>
        (quando o manual sumiu ou os fios não têm etiqueta). Esta aula cobre os três.</p>
        <div class="destaque"><strong>Antes de tudo:</strong> confira na etiqueta a <strong>tensão do ventilador</strong> (127 V ou 220 V) e compare com a do ponto.
        Ventilador de 127 V ligado em 220 V queima o motor em pouco tempo.</div>

        <h2>Como o motor funciona</h2>
        <p>O motor do ventilador de teto é um <strong>motor monofásico com capacitor permanente</strong>. Dentro dele há duas bobinas:</p>
        <ul>
          <li><strong>Bobina principal (de trabalho):</strong> recebe a tensão da rede.</li>
          <li><strong>Bobina auxiliar (de partida):</strong> fica em série com o <strong>capacitor</strong>. O capacitor atrasa a corrente nessa bobina e cria o campo girante que faz o motor partir e girar.</li>
        </ul>
        <p>As duas bobinas têm um ponto em comum, o <strong>comum</strong>. Por isso o motor costuma ter três fios: comum, principal e auxiliar.</p>

        <h2>Identificação: quando não há manual</h2>
        <p>As cores dos fios <strong>mudam de marca para marca</strong>. Se houver manual ou etiqueta com o esquema, siga o esquema. Se não houver, dá para descobrir as bobinas com o multímetro.</p>
        ${foto("vent-multimetro.jpg", "Eletricista medindo com multímetro os fios do motor de um ventilador desmontado na bancada", "Medição de resistência nos fios do motor, com tudo desligado.")}
        ${fig("vent-identificacao", "Esquema do motor com comum, bobina principal, bobina auxiliar e capacitor, e tabela de medições de resistência", "Identificação das bobinas pela resistência (valores de exemplo).")}
        <ol>
          <li>Com tudo <strong>desligado e desconectado</strong>, coloque o multímetro na escala de resistência (Ω).</li>
          <li>Meça os três pares de fios: 1-2, 1-3 e 2-3. Anote os valores.</li>
          <li>A <strong>maior leitura</strong> é entre principal e auxiliar, porque nela as duas bobinas estão em série. O fio que <strong>não</strong> participa da maior leitura é o <strong>comum</strong>.</li>
          <li>Entre o comum e os outros dois: a <strong>menor</strong> resistência costuma ser a <strong>principal</strong> e a maior, a <strong>auxiliar</strong>.</li>
          <li>Confira: comum-principal + comum-auxiliar deve dar, aproximadamente, a maior leitura.</li>
        </ol>
        <p>Em muitos ventiladores as duas bobinas são <strong>iguais</strong> (mesma resistência). Nesses, qualquer uma pode ser a "auxiliar": a que recebe o capacitor define o sentido de giro.</p>
        <div class="destaque">Leitura <strong>infinita</strong> (circuito aberto) numa bobina indica bobina interrompida. Leitura perto de <strong>zero</strong> indica curto. Nos dois casos o motor precisa de reparo.</div>

        <h2>O capacitor e as velocidades</h2>
        ${foto("vent-controle-capacitor.jpg", "Controle de parede de ventilador aberto mostrando os fios, ao lado de um capacitor preto com dois fios", "Controle de parede (velocidade e luz) aberto e um capacitor de ventilador.")}
        <ul>
          <li>O capacitor vem marcado em <strong>µF</strong> (microfarad) e com a <strong>tensão de isolação</strong> (por exemplo, 250 V). Na troca, use o <strong>mesmo valor em µF</strong> e tensão igual ou maior.</li>
          <li>Muitos controles de parede mudam a velocidade trocando o capacitor: <strong>capacitância menor, giro mais lento</strong>.</li>
          <li><strong>Reversão</strong> (ventilação ↔ exaustão): inverte-se a ligação da bobina auxiliar em relação à principal. No controle, isso é a chave de reversão. Só inverta com o ventilador <strong>parado</strong>.</li>
          <li>Capacitor tem carga mesmo desligado: antes de mexer, descarregue-o com segurança.</li>
        </ul>

        <h2>Ligação com o controle de parede</h2>
        ${fig("vent-ligacao", "Esquema: fase, neutro e terra no alto; neutro e terra descem ao borne do ventilador (N e T); a fase vai ao controle de parede, que devolve o retorno do motor (M) e o retorno da luz (L); em tracejado, a opção de comandar a luz pelo interruptor do cômodo", "Ligação com controle de parede. Tracejado: luz pelo interruptor do cômodo.")}
        <ul>
          <li><strong>Fase</strong> do circuito vai para o controle (é ele que liga e desliga).</li>
          <li>Do controle saem os <strong>retornos</strong>: um para a <strong>luz</strong> e o(s) do <strong>motor</strong> (velocidades e reversão, conforme o modelo).</li>
          <li><strong>Neutro</strong> vai direto ao ventilador (motor e luz). Use o neutro <strong>do mesmo circuito</strong> da fase: neutro de outro circuito faz o DR desarmar.</li>
          <li><strong>Terra</strong> vai à carcaça/suporte metálico, quando o ventilador tiver borne de terra.</li>
          <li>Os bornes do controle vêm marcados (fase, neutro, luz, motor…) e <strong>mudam de modelo para modelo</strong>: siga o esquema do fabricante.</li>
          <li><strong>Opção:</strong> se o cliente preferir, a <strong>luz</strong> do ventilador pode ser comandada pelo <strong>interruptor do cômodo</strong> (tracejado no esquema): o retorno da luz sai do interruptor, e o controle fica só com o motor.</li>
          <li>Emendas com <strong>conectores</strong> adequados, dentro da caixa, sem fio de cobre exposto.</li>
        </ul>
        <p>O consumo é pequeno (em geral, de 60 W a 150 W com a luz), então o ventilador costuma ficar no circuito de iluminação do cômodo.</p>

        <h2>Fixação e altura</h2>
        ${foto("vent-fixacao.jpg", "Eletricista de óculos e luvas, numa escada, fixando o suporte do ventilador na laje de concreto", "Suporte parafusado direto na laje, com o circuito desligado.")}
        ${fig("vent-instalacao", "Vista lateral: ventilador preso na laje por haste, forro abaixo da laje, pás a 2,30 m ou mais do piso", "Fixe na estrutura e respeite a altura das pás.")}
        <ul>
          <li>Fixe <strong>na laje ou na estrutura</strong> (viga, caibro reforçado), com bucha e parafuso ou gancho próprios para o peso e a vibração. <strong>Nunca só no forro</strong> de gesso ou PVC.</li>
          <li>Com forro rebaixado, use haste mais longa ou tirante até a laje.</li>
          <li>Altura: em geral, as <strong>pás a 2,30 m ou mais do piso</strong>. Confira a altura e as distâncias mínimas no manual do seu modelo.</li>
          <li>Deixe folga das pás para paredes, luminárias, portas e móveis altos.</li>
        </ul>

        <h2>Passo a passo da instalação</h2>
        <ol>
          <li><strong>Desligue o disjuntor</strong> e confirme a ausência de tensão com o detector ou o multímetro (veja o curso de Segurança).</li>
          <li>Confira a tensão do ventilador e a fixação no teto.</li>
          <li>Monte a haste, a canopla e o suporte. Muitos modelos permitem <strong>pendurar o ventilador no suporte</strong> enquanto você liga os fios.</li>
          <li>Faça as ligações: neutro, retornos do controle, terra. Acomode os fios na caixa sem prensar na canopla.</li>
          <li>Instale o controle de parede seguindo o esquema dele.</li>
          <li>Coloque as <strong>pás</strong> com todos os parafusos bem apertados e a luminária.</li>
          <li>Religue e teste: luz, <strong>todas as velocidades</strong> e a reversão.</li>
          <li>Se o ventilador <strong>balançar</strong>, reaperte as pás e o suporte e use o kit de balanceamento.</li>
        </ol>

        <h2>Problemas comuns</h2>
        <table>
          <thead><tr><th>Sintoma</th><th>Causa provável</th></tr></thead>
          <tbody>
            <tr><td>Gira devagar ou só parte com um empurrão</td><td>Capacitor fraco ou queimado</td></tr>
            <tr><td>Zumbe e não gira</td><td>Capacitor, bobina auxiliar interrompida ou eixo travado</td></tr>
            <tr><td>Balança muito</td><td>Pás desbalanceadas, parafusos frouxos, suporte fraco</td></tr>
            <tr><td>Uma velocidade não funciona</td><td>Capacitor daquela velocidade no controle, ou ligação errada</td></tr>
            <tr><td>DR desarma ao ligar</td><td>Neutro de outro circuito, ou fuga para a carcaça</td></tr>
            <tr><td>Controle esquenta</td><td>Ligação errada ou controle incompatível com o ventilador</td></tr>
          </tbody>
        </table>

        <h2>Teste rápido</h2>
        <details><summary>1. Num motor de 3 fios você mediu: A-B = 30 Ω, A-C = 50 Ω, B-C = 80 Ω. Qual é o comum?</summary><p><strong>O fio A.</strong> A maior leitura (80 Ω) é entre B e C, as duas bobinas em série. O fio que fica fora dela é o comum. Confere: 30 + 50 = 80.</p></details>
        <details><summary>2. O ventilador gira devagar e só pega se alguém der um empurrão nas pás. Causa mais provável?</summary><p>O <strong>capacitor</strong> está fraco ou queimado. Troque por outro com o mesmo valor em µF e tensão igual ou maior.</p></details>
        <details><summary>3. O teto tem forro de gesso. Onde fixar o ventilador?</summary><p>Na <strong>laje ou na estrutura</strong>, com haste ou tirante passando pelo forro. O forro não aguenta o peso e a vibração.</p></details>
        <details><summary>4. Como o controle inverte o sentido de giro (ventilação/exaustão)?</summary><p>Invertendo a ligação da <strong>bobina auxiliar</strong> (com o capacitor) em relação à principal. Faça a reversão com o ventilador parado.</p></details>
        <details><summary>5. Depois de instalado, o DR desarma ao ligar o ventilador. O neutro foi puxado de outro circuito. O que fazer?</summary><p>Ligar o ventilador no <strong>neutro do mesmo circuito</strong> da fase. Com neutro de outro circuito, o DR vê diferença de corrente e desarma.</p></details>
      `
    }
  };
})();
