/*
 * Aula especial: Multímetro na Prática (como usar e o que é cada função).
 * Chave = "<módulo>-<aula>" (mesma ordem de data/cursos.js).
 * Texto original da Rota Industrial. Os botões e as marcas mudam de fabricante para fabricante: a aula ensina o padrão e manda conferir o manual.
 */
window.ROTA_AULAS = window.ROTA_AULAS || {};
(function () {
  const fig = (nome, alt, legenda) =>
    '<figure class="diagrama"><img src="assets/img/diagramas/' + nome + '.svg" alt="' + alt + '" loading="lazy"><figcaption>' + legenda + "</figcaption></figure>";
  // fotos ilustrativas (geradas com IA no Gemini): servem de ilustração; a referência técnica são os diagramas
  const foto = (arq, alt, legenda) =>
    '<figure class="foto"><img src="assets/img/fotos/' + arq + '" alt="' + alt + '" loading="lazy" width="1280" height="720"><figcaption>' + legenda + " <em>(ilustração gerada por IA)</em></figcaption></figure>";

  window.ROTA_AULAS["multimetro"] = {
    "1-1": {
      duracao: "15 min de leitura",
      texto: `
        ${foto("mult-capa.jpg", "Multímetro digital amarelo com ponteiras vermelha e preta sobre uma bancada de eletricista", "O multímetro digital: o instrumento que o eletricista mais usa no dia a dia.")}

        <h2>Um instrumento, várias funções</h2>
        <p>O multímetro junta num aparelho só vários instrumentos: o <strong>voltímetro</strong> (mede tensão), o <strong>amperímetro</strong> (mede corrente)
        e o <strong>ohmímetro</strong> (mede resistência). Os modelos comuns também testam <strong>continuidade</strong> e <strong>diodos</strong>, e muitos medem
        <strong>capacitância</strong>, <strong>frequência</strong> e <strong>temperatura</strong>.</p>
        <p>Quem sabe usar o multímetro deixa de "achar" e passa a <strong>medir</strong>: confirma se tem tensão, descobre o fio rompido,
        testa o fusível, o capacitor e a bobina antes de trocar a peça.</p>

        <h2>Digital ou analógico?</h2>
        <ul>
          <li><strong>Digital:</strong> mostra o número no visor, é mais preciso e mais fácil de ler. É o que você vai usar quase sempre.</li>
          <li><strong>Analógico (de ponteiro):</strong> mostra a medida num ponteiro sobre uma escala. É bom para ver variação, mas exige escolher a escala certa e ler com cuidado. Hoje é pouco usado.</li>
        </ul>

        <h2>As partes do multímetro</h2>
        ${fig("mult-seletor", "Desenho de um multímetro digital com visor, botões, chave seletora e quatro bornes, com a explicação de cada posição do seletor", "Seletor, bornes e o que é cada posição. A ordem e os símbolos mudam de modelo para modelo.")}
        <ul>
          <li><strong>Visor (display):</strong> mostra o valor, a unidade e avisos (bateria fraca, AUTO, HOLD).</li>
          <li><strong>Chave seletora:</strong> escolhe o que medir. Gire sempre com as ponteiras <strong>fora</strong> do circuito.</li>
          <li><strong>Botões:</strong> mudam o modo da função escolhida (veja a tabela abaixo).</li>
          <li><strong>Bornes:</strong> as entradas das ponteiras. A ponteira preta vai <strong>sempre no COM</strong>. A vermelha vai no <strong>VΩ</strong> para quase tudo
          e só vai para o <strong>mA</strong> ou o <strong>10A</strong> quando for medir corrente.</li>
          <li><strong>Ponteiras:</strong> os cabos de medição. Use ponteiras com proteção nos dedos e capa na ponta; troque se o isolamento estiver rachado.</li>
        </ul>

        <h2>O que cada símbolo do seletor quer dizer</h2>
        <table>
          <thead><tr><th>Símbolo</th><th>Função</th><th>Exemplo de uso</th></tr></thead>
          <tbody>
            <tr><td><strong>V~</strong> (ou VAC)</td><td>Tensão alternada</td><td>Tomada, quadro de distribuição, saída de transformador</td></tr>
            <tr><td><strong>V⎓</strong> (ou VDC)</td><td>Tensão contínua</td><td>Pilha, bateria de carro, fonte de 12 V, painel solar</td></tr>
            <tr><td><strong>mV</strong></td><td>Tensão muito pequena</td><td>Sinal de sensor, termopar</td></tr>
            <tr><td><strong>Ω</strong></td><td>Resistência</td><td>Resistência de chuveiro, bobina de contator, motor</td></tr>
            <tr><td><strong>)))</strong> (som)</td><td>Continuidade com bip</td><td>Fio rompido, fusível, contato de interruptor</td></tr>
            <tr><td><strong>▶|</strong></td><td>Teste de diodo</td><td>Diodo, ponte retificadora, LED</td></tr>
            <tr><td><strong>-||-</strong> (F)</td><td>Capacitância</td><td>Capacitor de motor ou de ventilador</td></tr>
            <tr><td><strong>Hz</strong> e <strong>%</strong></td><td>Frequência e ciclo de trabalho</td><td>Rede de 60 Hz, saída de inversor, sinal PWM</td></tr>
            <tr><td><strong>°C / °F</strong></td><td>Temperatura (com sonda)</td><td>Temperatura de motor, conexão aquecida</td></tr>
            <tr><td><strong>µA, mA</strong></td><td>Corrente pequena</td><td>Consumo de placa eletrônica, sensor 4 a 20 mA</td></tr>
            <tr><td><strong>A</strong> (10A)</td><td>Corrente alta</td><td>Consumo de carga pequena, sempre em série</td></tr>
          </tbody>
        </table>
        <p>Em muitos aparelhos, uma mesma posição tem duas ou três funções (por exemplo, Ω, continuidade e diodo juntos). O botão <strong>SEL</strong> (ou FUNC)
        troca entre elas. Olhe o visor para saber qual está ativa.</p>

        <h2>Os botões</h2>
        <table>
          <thead><tr><th>Botão</th><th>O que faz</th></tr></thead>
          <tbody>
            <tr><td><strong>HOLD</strong></td><td>Congela o valor no visor. Útil quando você não consegue olhar o aparelho na hora da medição. Lembre de soltar depois, senão a próxima leitura engana.</td></tr>
            <tr><td><strong>RANGE</strong></td><td>Sai do modo automático (AUTO) e deixa você escolher a escala na mão.</td></tr>
            <tr><td><strong>SEL / FUNC</strong></td><td>Troca entre as funções da mesma posição (V~ e V⎓, Ω e continuidade, °C e °F).</td></tr>
            <tr><td><strong>REL / Δ</strong></td><td>Zera o visor e passa a mostrar a diferença a partir dali. Serve para descontar a resistência das ponteiras.</td></tr>
            <tr><td><strong>MAX / MIN</strong></td><td>Guarda o maior e o menor valor medidos. Bom para pegar uma queda de tensão na partida de um motor.</td></tr>
            <tr><td><strong>Luz</strong></td><td>Acende o visor em local escuro, como dentro de um quadro.</td></tr>
          </tbody>
        </table>

        <h2>Lendo o visor</h2>
        <ul>
          <li><strong>OL</strong> (overload): o valor passou do limite da escala. Em Ω e em continuidade, significa circuito <strong>aberto</strong>.</li>
          <li><strong>Sinal de menos</strong> em tensão contínua: as ponteiras estão invertidas. O valor está certo, só a polaridade é a contrária.</li>
          <li><strong>Prefixos:</strong> m = mili (÷1000), k = quilo (×1000), M = mega (×1.000.000), µ = micro (÷1.000.000). <em>12,5 kΩ</em> são 12.500 Ω.</li>
          <li><strong>Desenho de bateria:</strong> bateria fraca. Troque logo, porque bateria fraca dá leitura errada.</li>
        </ul>

        <h2>Automático ou manual</h2>
        <p>No multímetro <strong>automático</strong> (AUTO), você só escolhe a grandeza e ele acha a escala sozinho. No <strong>manual</strong>, você escolhe a escala
        (200 V, 600 V…). A regra do manual é começar pela <strong>maior escala</strong> e ir descendo até a leitura ficar com mais casas.
        Se aparecer OL, a escala está pequena demais.</p>

        <h2>Contagens e True RMS</h2>
        <p>A <strong>contagem</strong> (2000, 6000, 20000 "counts") diz quantos números o visor mostra. Com 6000 contagens, a escala de 6 V vai até 5,999 V.
        Quanto mais contagens, mais detalhe na leitura.</p>
        <p>O <strong>True RMS</strong> mede certo mesmo quando a onda não é uma senoide perfeita, como na saída de inversores de frequência, dimmers e fontes chaveadas.
        Um multímetro comum pode errar bastante nesses casos. Para trabalho em indústria, prefira um modelo True RMS.</p>

        <h2>Segurança: categoria e fusíveis</h2>
        <ul>
          <li><strong>Categoria (CAT):</strong> o aparelho e as ponteiras precisam ter categoria igual ou maior que a do ponto medido. CAT II serve para tomadas,
          CAT III para quadros e instalação fixa, CAT IV para a entrada de energia. Prefira CAT III 600 V ou mais.</li>
          <li><strong>Fusíveis:</strong> os bornes de corrente são protegidos por fusíveis internos. Na troca, use o mesmo tipo e o mesmo valor do manual, nunca um fio ou um fusível comum.</li>
          <li><strong>Antes de medir:</strong> confira o seletor e os bornes, olhe o estado das ponteiras e, para confirmar ausência de tensão, teste o multímetro numa fonte conhecida antes e depois.</li>
        </ul>
        <div class="destaque"><strong>Regra de ouro:</strong> nunca meça tensão com a ponteira vermelha no borne de corrente (mA ou 10A). Esse borne tem resistência quase zero:
        encostar numa tomada assim é fazer um curto-circuito com o aparelho na mão.</div>

        <h2>Como escolher um multímetro</h2>
        <ul>
          <li>Categoria <strong>CAT III 600 V</strong> ou mais, com marca e certificação.</li>
          <li><strong>True RMS</strong> se você for trabalhar com inversores e eletrônica.</li>
          <li>Continuidade com <strong>bip rápido</strong>, visor com luz e bom número de contagens.</li>
          <li>Se a sua rotina é medir corrente em quadro, um <strong>alicate amperímetro</strong> resolve melhor (veja a aula 2).</li>
        </ul>

        <h2>Teste rápido</h2>
        <details><summary>1. Em que borne fica a ponteira preta?</summary><p>Sempre no <strong>COM</strong> (comum), em qualquer medição.</p></details>
        <details><summary>2. O visor mostra OL na função de resistência. O que isso quer dizer?</summary><p>A resistência passou do limite: o circuito está <strong>aberto</strong> (sem caminho), como um fio rompido ou um fusível queimado.</p></details>
        <details><summary>3. Para que serve o botão HOLD?</summary><p>Para <strong>congelar a leitura</strong> no visor, quando não dá para olhar o aparelho na hora da medição.</p></details>
        <details><summary>4. Num multímetro manual, por qual escala começar a medir uma tensão desconhecida?</summary><p>Pela <strong>maior escala</strong>, descendo até ter uma leitura com mais casas. Começar pequeno pode dar OL ou danificar o aparelho.</p></details>
        <details><summary>5. Por que preferir um multímetro True RMS na indústria?</summary><p>Porque ele mede certo mesmo com <strong>ondas distorcidas</strong>, como na saída de inversores de frequência e fontes chaveadas.</p></details>
      `
    },
    "1-2": {
      duracao: "15 min de leitura",
      texto: `
        <h2>Tensão: sempre em paralelo</h2>
        <p>Para medir tensão, as ponteiras tocam os <strong>dois pontos</strong> entre os quais você quer saber a diferença de potencial, com o circuito <strong>ligado</strong>.
        O multímetro fica em <strong>paralelo</strong> com o que está sendo medido e não interrompe nada.</p>
        ${fig("medicao-tensao-corrente", "Esquema com o multímetro em paralelo para medir tensão e em série para medir corrente", "Tensão em paralelo, corrente em série.")}

        <h2>Tensão alternada (V~): tomada e quadro</h2>
        ${foto("mult-tomada.jpg", "Mão de eletricista com luva encostando as ponteiras do multímetro nos furos de uma tomada de parede", "Medindo a tensão da tomada: ponteiras firmes, dedos atrás da proteção.")}
        <ol>
          <li>Ponteira preta no <strong>COM</strong> e vermelha no <strong>VΩ</strong>.</li>
          <li>Seletor em <strong>V~</strong> (no manual, escala de 600 V ou 750 V).</li>
          <li>Teste o multímetro numa tomada que você sabe que está ligada.</li>
          <li>Encoste as ponteiras nos dois pontos e leia o visor.</li>
        </ol>
        <p>Numa tomada, vale medir os três pares de pontos:</p>
        <table>
          <thead><tr><th>Entre</th><th>Leitura esperada (rede 127/220 V)</th><th>O que indica</th></tr></thead>
          <tbody>
            <tr><td>Fase e neutro</td><td>cerca de 127 V (ou 220 V)</td><td>A tensão de trabalho da tomada</td></tr>
            <tr><td>Fase e terra</td><td>quase igual a fase e neutro</td><td>Terra ligado e funcionando</td></tr>
            <tr><td>Neutro e terra</td><td>perto de 0 V (poucos volts)</td><td>Neutro em bom estado. Valor alto indica neutro ruim ou sobrecarregado</td></tr>
          </tbody>
        </table>
        <p>Em 220 V entre duas fases, as duas leituras contra o neutro dão cerca de 127 V cada uma. A tensão da rede varia um pouco: leituras de alguns volts
        acima ou abaixo do nominal são normais.</p>

        <h2>Tensão contínua (V⎓): pilhas, baterias e fontes</h2>
        <ul>
          <li>Seletor em <strong>V⎓</strong>. Vermelha no positivo, preta no negativo.</li>
          <li>Se aparecer <strong>sinal de menos</strong>, as ponteiras estão invertidas. O valor está certo.</li>
          <li>Pilha AA nova dá cerca de 1,5 V a 1,6 V. Bateria de carro em repouso, perto de 12,6 V quando carregada.</li>
          <li>Fonte de 12 V ou 24 V de painel: meça na saída, com e sem carga. Se a tensão cai muito com carga, a fonte está fraca.</li>
        </ul>

        <h2>Tensão fantasma</h2>
        <p>Às vezes o multímetro mostra dezenas de volts num fio que está <strong>desligado</strong>. Isso acontece porque o fio solto corre junto de outros fios
        energizados no mesmo eletroduto, e o multímetro digital, muito sensível, lê essa tensão induzida. Ela não tem força para alimentar nada.</p>
        <p>Alguns multímetros têm a função <strong>LoZ</strong> (baixa impedância), que "puxa" o circuito e faz a tensão fantasma sumir. Sem essa função,
        desconfie de leituras estranhas em fios soltos e confirme com outro método.</p>

        <h2>Corrente: sempre em série</h2>
        <p>Para medir corrente com o multímetro, a corrente precisa <strong>passar por dentro dele</strong>. Você abre o circuito e coloca o multímetro no meio,
        em <strong>série</strong>.</p>
        <ol>
          <li>Desligue o circuito.</li>
          <li>Ponteira vermelha no borne <strong>10A</strong> (ou no <strong>mA</strong>, se a corrente for pequena e você tiver certeza).</li>
          <li>Seletor em <strong>A</strong> (ou mA), alternada ou contínua conforme o circuito.</li>
          <li>Abra o circuito num ponto e ligue as ponteiras nas duas pontas, uma de cada lado.</li>
          <li>Ligue o circuito, leia e desligue de novo antes de desmontar.</li>
          <li><strong>Volte a ponteira vermelha para o VΩ</strong> logo depois. É aí que acontece o acidente da próxima medição.</li>
        </ol>
        <div class="destaque"><strong>Atenção:</strong> o borne de 10 A costuma aguentar a corrente máxima só por alguns segundos (veja o manual, em geral 10 a 30 segundos).
        Nunca ligue o multímetro em corrente em paralelo com uma fonte: é curto-circuito, queima o fusível e pode causar arco elétrico.</div>

        <h2>Alicate amperímetro: corrente sem abrir o circuito</h2>
        ${foto("mult-alicate.jpg", "Alicate amperímetro abraçando um único fio dentro de um quadro de distribuição", "O alicate abraça um só condutor e mede a corrente sem desligar nada.")}
        <p>Na prática, o eletricista mede corrente com o <strong>alicate amperímetro</strong>. A garra abraça o fio e mede o campo magnético que a corrente cria. Não precisa
        desligar nem abrir o circuito.</p>
        <ul>
          <li>Abrace <strong>um condutor só</strong>. Se abraçar um cabo com fase e neutro juntos, as correntes vão e voltam, os campos se anulam e o visor mostra perto de zero.</li>
          <li>Centralize o fio na garra e feche bem a garra.</li>
          <li>Alicates comuns medem só corrente alternada. Para corrente contínua (bateria, painel solar), o alicate precisa ter a função <strong>A⎓</strong>.</li>
          <li>Para correntes muito pequenas, dê algumas voltas com o fio dentro da garra e divida a leitura pelo número de voltas.</li>
        </ul>

        <h2>Teste rápido</h2>
        <details><summary>1. Como o multímetro é ligado para medir tensão?</summary><p>Em <strong>paralelo</strong>, com as ponteiras nos dois pontos e o circuito ligado.</p></details>
        <details><summary>2. Medindo uma pilha, o visor mostrou -1,52 V. O que aconteceu?</summary><p>As <strong>ponteiras estão invertidas</strong>. A tensão é 1,52 V; o sinal só mostra que a polaridade está trocada.</p></details>
        <details><summary>3. Numa tomada, quanto se espera medir entre neutro e terra?</summary><p><strong>Perto de 0 V</strong>, no máximo poucos volts. Valor alto indica problema no neutro.</p></details>
        <details><summary>4. Você abraçou com o alicate um cabo PP inteiro (fase e neutro juntos) e o visor marcou quase zero. Por quê?</summary><p>Porque a corrente que vai pela fase volta pelo neutro: os <strong>campos se anulam</strong>. Abrace um condutor só.</p></details>
        <details><summary>5. Depois de medir corrente pelo borne 10A, o que fazer antes da próxima medição?</summary><p><strong>Voltar a ponteira vermelha para o VΩ</strong>. Medir tensão com ela no 10A causa um curto.</p></details>
      `
    },
    "1-3": {
      duracao: "15 min de leitura",
      texto: `
        <h2>Resistência (Ω): sempre com tudo desligado</h2>
        <p>Para medir resistência, o próprio multímetro manda uma corrente pequena pelo componente e calcula a resistência. Por isso o circuito precisa estar
        <strong>desligado</strong>: tensão externa estraga a medida e pode danificar o aparelho.</p>
        <ul>
          <li>Ponteiras no <strong>COM</strong> e no <strong>VΩ</strong>, seletor em <strong>Ω</strong>.</li>
          <li>Encoste uma ponteira na outra: deve dar perto de 0 Ω (a resistência das ponteiras). Com o botão <strong>REL</strong>, dá para descontar esse valor.</li>
          <li>Meça o componente <strong>fora do circuito</strong> ou com um terminal solto. Ligado ao resto, outros caminhos alteram a leitura.</li>
          <li>Não segure as duas pontas metálicas com os dedos: o seu corpo entra em paralelo e muda a medida, principalmente em valores altos.</li>
        </ul>
        <p>Exemplo prático: um chuveiro de 5.500 W em 220 V tem resistência de cerca de 220² ÷ 5.500 = <strong>8,8 Ω</strong>. Se você medir OL, a resistência está
        queimada (aberta).</p>

        <h2>Continuidade ()))): o bip</h2>
        ${foto("mult-continuidade.jpg", "Multímetro testando a continuidade de um fusível de cartucho sobre a bancada", "Teste de continuidade num fusível: bip é fusível bom, silêncio é fusível queimado.")}
        <p>A continuidade é uma medida de resistência com aviso sonoro: o multímetro <strong>apita</strong> quando a resistência é bem baixa (em geral abaixo de 30 a 50 Ω).
        Você não precisa olhar o visor.</p>
        <ul>
          <li><strong>Fusível:</strong> apitou, está bom. Silêncio (OL), está queimado.</li>
          <li><strong>Fio rompido:</strong> encoste uma ponteira em cada ponta do fio.</li>
          <li><strong>Achar um fio no eletroduto:</strong> numa ponta, junte dois fios; na outra, procure o par que apita.</li>
          <li><strong>Interruptor, contato de botoeira ou de contator:</strong> apita fechado, silêncio aberto.</li>
        </ul>
        <p>Como na resistência, o teste é feito com o circuito <strong>desligado</strong>.</p>

        <h2>Diodo (▶|)</h2>
        <p>No teste de diodo, o multímetro mostra a <strong>tensão de condução</strong> do diodo, em volts.</p>
        ${fig("mult-diodo", "Teste de diodo: polarização direta mostra 0,58 V e polarização reversa mostra OL", "Um diodo bom conduz num sentido e bloqueia no outro.")}
        <ul>
          <li><strong>Direta</strong> (vermelha no anodo, preta no catodo): diodo de silício bom mostra cerca de 0,5 a 0,7 V.</li>
          <li><strong>Reversa</strong> (ponteiras invertidas): mostra OL.</li>
          <li>Leitura baixa nos dois sentidos: diodo em <strong>curto</strong>. OL nos dois sentidos: diodo <strong>aberto</strong>.</li>
          <li>Um LED na posição direta costuma mostrar 1,6 a 3 V e pode até acender fraquinho.</li>
        </ul>

        <h2>Capacitância (-||-)</h2>
        <p>Mede o valor do capacitor em microfarads (µF), como o capacitor de partida de motores e de ventiladores.</p>
        <ul>
          <li>Desligue e <strong>descarregue o capacitor</strong> antes de medir (por exemplo, com um resistor entre os terminais). Capacitor carregado pode dar choque e queimar o multímetro.</li>
          <li>Compare a leitura com o valor escrito no corpo do capacitor. A tolerância costuma estar impressa (±5%, por exemplo).</li>
          <li>Um capacitor de 5 µF que mede 3 µF está <strong>fraco</strong>: o motor parte devagar ou nem parte.</li>
          <li>A leitura demora alguns segundos para firmar em valores altos.</li>
        </ul>

        <h2>Frequência (Hz) e ciclo de trabalho (%)</h2>
        <p>A frequência mostra quantos ciclos por segundo tem a tensão. A rede brasileira tem <strong>60 Hz</strong>. Na saída de um inversor de frequência,
        a frequência muda com a velocidade do motor. O ciclo de trabalho (%) mostra quanto tempo um sinal pulsado (PWM) fica ligado em cada ciclo.</p>

        <h2>Temperatura (°C)</h2>
        <p>Com uma <strong>sonda termopar</strong> (em geral do tipo K) ligada nos bornes indicados no manual, o multímetro mede temperatura. Serve para conferir
        aquecimento de motor, de conexão frouxa ou de disjuntor.</p>

        <h2>Detector de tensão sem contato (NCV)</h2>
        <p>Alguns multímetros têm a função <strong>NCV</strong>: aproximando o aparelho de um fio, ele apita se houver tensão alternada. É bom para achar a fase rapidamente,
        mas <strong>não serve para garantir que não há tensão</strong>. Para trabalhar com segurança, confirme a ausência de tensão medindo com as ponteiras.</p>

        <h2>Problemas comuns com o multímetro</h2>
        <table>
          <thead><tr><th>Sintoma</th><th>Causa provável</th></tr></thead>
          <tbody>
            <tr><td>Não mede corrente (sempre 0)</td><td>Fusível interno do borne queimado</td></tr>
            <tr><td>Números estranhos ou pulando</td><td>Bateria fraca, ponteira com mau contato ou função errada</td></tr>
            <tr><td>Mede tensão em fio desligado</td><td>Tensão fantasma (induzida): confirme com LoZ ou outro método</td></tr>
            <tr><td>Resistência diferente do esperado</td><td>Componente ainda ligado ao circuito, ou dedos nas pontas</td></tr>
            <tr><td>Leitura parada mesmo mudando o ponto</td><td>HOLD ativado</td></tr>
          </tbody>
        </table>
        <p>Para testar o fusível do borne de corrente: seletor em Ω, ponteira vermelha no VΩ e a ponta dela encostada <strong>dentro do borne 10A</strong>.
        Leitura baixa indica fusível bom; OL indica fusível queimado. Confira no manual o valor esperado do seu modelo.</p>

        <h2>Teste rápido</h2>
        <details><summary>1. Por que a resistência deve ser medida com o circuito desligado?</summary><p>Porque o multímetro usa a <strong>própria corrente</strong> para medir. Tensão externa estraga a leitura e pode danificar o aparelho.</p></details>
        <details><summary>2. No teste de continuidade, um fusível não apitou (OL). O que isso indica?</summary><p>O fusível está <strong>queimado</strong> (aberto). Fusível bom apita.</p></details>
        <details><summary>3. No teste de diodo, a polarização direta mostra 0,6 V e a reversa mostra OL. Como está o diodo?</summary><p>O diodo está <strong>bom</strong>: conduz num sentido e bloqueia no outro.</p></details>
        <details><summary>4. O que fazer antes de medir um capacitor?</summary><p><strong>Descarregar o capacitor</strong>, com o circuito desligado. Carregado, ele pode dar choque e queimar o multímetro.</p></details>
        <details><summary>5. O detector sem contato (NCV) não apitou perto de um fio. Já dá para mexer nele?</summary><p><strong>Não.</strong> O NCV ajuda a achar a fase, mas não garante ausência de tensão. Confirme medindo com as ponteiras.</p></details>
      `
    }
  };
})();
