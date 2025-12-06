# tabelaNumerologia.py

tabela_numeros = {
    'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 8, 'G': 3, 'H': 5, 'I': 1,
    'J': 1, 'K': 2, 'L': 3, 'M': 4, 'N': 5, 'O': 7, 'P': 8, 'Q': 1, 'R': 2,
    'S': 3, 'T': 4, 'U': 6, 'V': 6, 'W': 6, 'X': 6, 'Y': 1, 'Z': 7, 'ç': 6,
}

tabela_acentos = {
    '́': 2,   # agudo
    '̀': 2,   # grave
    '̈': 2,   # trema
    "'": 2,   # apóstrofo simples
    "’": 2,   # apóstrofo tipográfico
    '̂': 7,   # circunflexo
    '̃': 3,   # til
    'º': 7,   # ordinal
}

vogais = ['A', 'E', 'I', 'O', 'U', 'Y']


numeros_harmonicos = {
  1: [2, 4, 9],
  2: [1, 2, 3, 4, 5, 6, 7, 8, 9],
  3: [2, 3, 6, 8, 9],
  4: [1, 2, 6, 7],
  5: [2, 5, 6, 7, 9],
  6: [2, 3, 4, 5, 6, 9],
  7: [2, 4, 5, 7],
  8: [2, 3, 9],
  9: [1, 2, 3, 5, 6, 8, 9]
}

cores_favoraveis = {
    1: {
        "descricao": "amarelo e laranja, castanho, dourado, verde, creme e branco",
        "cores": ["amarelo", "laranja", "castanho", "dourado", "verde", "creme", "branco"]
    },
    2: {
        "descricao": "Todos os tons de verde, creme, branco e cinza",
        "cores": ["verde", "creme", "branco", "cinza"]
    },
    3: {
        "descricao": "Violeta, vinho, púrpura e vermelho",
        "cores": ["violeta", "vinho", "púrpura", "vermelho"]
    },
    4: {
        "descricao": "Azul, cinza, púrpura e ouro",
        "cores": ["azul", "cinza", "púrpura", "ouro"]
    },
    5: {
        "descricao": "Todas as cores claras, cinza e prateado",
        "cores": ["cores claras", "cinza", "prateado"]
    },
    6: {
        "descricao": "Rosa, azul e verde",
        "cores": ["rosa", "azul", "verde"]
    },
    7: {
        "descricao": "Verde, amarelo, branco, cinza e azul-claro",
        "cores": ["verde", "amarelo", "branco", "cinza", "azul-claro"]
    },
    8: {
        "descricao": "Púrpura, cinza, azul, preto e castanho",
        "cores": ["púrpura", "cinza", "azul", "preto", "castanho"]
    },
    9: {
        "descricao": "Vermelho, rosa, coral e vinho",
        "cores": ["vermelho", "rosa", "coral", "vinho"]
    },
    11: {
        "descricao": "Branco, violeta e cores claras",
        "cores": ["branco", "violeta", "cores claras"]
    },
    22: {
        "descricao": "Violeta, branco e cores claras",
        "cores": ["violeta", "branco", "cores claras"]
    }
}


dados_harmonia = [
    {
        "numero": 1,
        "Vibra com": [9],  # <--- Antes estava apenas 9
        "Atrai": [4, 8],
        "É oposto": [6, 7],
        "É passivo em relação a": [2, 3, 5],
    },
    {
        "numero": 2,
        "Vibra com": [8],  # <--- Colchetes adicionados
        "Atrai": [7, 9],
        "É oposto": [5],
        "É passivo em relação a": [1, 3, 4, 6],
    },
    {
        "numero": 3,
        "Vibra com": [7],
        "Atrai": [5, 6, 9],
        "É oposto": [4, 8],
        "É passivo em relação a": [1, 2],
    },
    {
        "numero": 4,
        "Vibra com": [6],
        "Atrai": [1, 8],
        "É oposto": [3, 5],
        "É passivo em relação a": [2, 7, 9],
    },
    {
        "numero": 5,
        "Vibra com": [5],
        "Atrai": [3, 9],
        "É oposto": [2, 4, 6],
        "É passivo em relação a": [1, 7, 8],
    },
    {
        "numero": 6,
        "Vibra com": [4],
        "Atrai": [3, 7, 9],
        "É oposto": [1, 8],
        "É passivo em relação a": [2],
    },
    {
        "numero": 7,
        "Vibra com": [3],
        "Atrai": [2, 6],
        "É oposto": [1, 9],
        "É passivo em relação a": [4, 5, 8],
    },
    {
        "numero": 8,
        "Vibra com": [2],
        "Atrai": [1, 4],
        "É oposto": [3, 6],
        "É passivo em relação a": [5, 7, 9],
    },
    {
        "numero": 9,
        "Vibra com": [1],
        "Atrai": [2, 3, 5, 6],
        "É oposto": [7],
        "É passivo em relação a": [4, 8],
    },
]

sequencia_negativa = {
    "111": """Sequência Negativa 111
A pessoa fica limitada, perdendo a coragem de se aventurar em algo novo. Pode,
também, ficar um longo período inativo (a), desempregado (a) ou mesmo impotente
para realizar o que quer que seja permanecendo nesse estado o tempo que durar o
Arcano que domina o período. Esta sequência indica, eventualmente, tendência para
desenvolver alguns distúrbios ou doenças cardíacas.""",

    "222": """Sequência Negativa 222
Esta sequência indica possibilidade de timidez e indecisão, podendo levar o (a) seu
(a) possuidor (a) a ser subjugado (a) por aqueles mais próximos, sejam eles amigos,
sócios, colegas de trabalho ou simplesmente conhecidos. Faz perder a autoestima,
limitando-o (a) quanto a seus projetos e realizações. Pode, eventualmente, surgir
alguma doença que provoque dependência.""",

    "333": """Sequência Negativa 333
Indica possibilidade de ser incompreendido (a), dificuldade no diálogo,
principalmente com colegas de trabalho e com a (o) companheira (o). Tem
dificuldade de se impor em seus projetos e para convencer as pessoas. Esta
sequência pode, eventualmente, indicar possibilidade de doenças respiratórias ou de
articulações.""",

    "444": """Sequência Negativa 444
Reflete dificuldade na realização profissional. Pode ser mal remunerado (a) e as
perspectivas profissionais serem difíceis, ou ter dificuldade em se manter no
emprego, ou se dar bem em qualquer atividade. Pode, eventualmente, indicar
possibilidade de doenças reumáticas ou arteriais.""",

    "555": """Sequência Negativa 555
Indica possíveis mudanças não desejadas de casa, de profissão ou meio social. Sob
esta influência, a pessoa tem frequentes altos e baixos, não se fixando
profissionalmente, sempre à procura de melhores oportunidades, e ter dificuldade
para as encontrar. Pode, também, causar fuga do meio social em que habita e a
desenvolver alguma doença de pele.""",

    "666": """Sequência Negativa 666
Indica possibilidade de haver decepções com amigos, sócios, parentes e até com o
cônjuge (namorada (o) ou companheira (o)), que não o (a) compreende em seus
propósitos e sentimentos. Algum tipo de doença cardíaca pode aparecer nesse
estado.""",

    "777": """Sequência Negativa 777
Faz com que se afaste de tudo e de todos. Pode levar ao desmando, transforma-lo
(a) em um ser dependente, vaidoso (a), arrogante e, consequentemente, vítima da
própria intolerância. A persistência nesse sentimento provoca sentimentos de
solidão, doenças nervosas, dependências e, eventualmente, algum tipo de câncer.""",

    "888": """Sequência Negativa 888
Esta sequência torna arredio (a), afastando-o (a) das atividades sociais. Caso não
seja evoluído (a) espiritualmente, poderá descontrolar-se emocionalmente com
muita facilidade. Sob esta vibração, poderá oscilar entre a riqueza e a pobreza e,
como consequência desse estresse, poderá desenvolver alguma doença.""",

    "999": """Sequência Negativa 999
Reflete uma tendência a passar por dificuldades financeiras, eventualmente perdas
de bens, eventuais fracassos nos negócios e vários tipos de provações provocadas
pelos períodos de estagnação. Tudo isto pode afetar o sistema nervoso e o coração."""

}


arcanos = {
    1: {
        "image": "https://i.ibb.co/PbRw50V/1-O-mago.jpg",
        "titulo": "ARCANO PESSOAL 1 - O MAGO ou ",
        "descricao": "Aponta para os dons e para o potencial criativo que ainda não se manifestaram. Pode surgir como um pressentimento, uma intuição, uma súbita rajada de energia com relação a novas oportunidades. Indica um momento de clareza e de identificação das possibilidades inexploradas. O Mago vem indicar que agora a viagem será possível, e que ele tem consciência de suas reais possibilidades e de sua capacidade, ainda que não desenvolvida. A atenção deve se voltar para a intuição e os pressentimentos, pois podem revelar as novas oportunidades que poderão surgir de modo inesperado. Representa a atividade mental consciente, a convicção e a direção e prontidão; a inteligência materializada pela vontade."
    },
    2: {
        "image": "https://i.ibb.co/1G16HZRQ/2-A-Sacerdotisa.jpg",
        "titulo": "ARCANO PESSOAL 2 - A PAPISA ou A SACERDOTISA",
        "descricao": "Indica força e intuição e sugere o encontro com o mundo interior. O indivíduo pode estar sendo conduzido para esse mundo sem qualquer explicação por intermédio de seu interesse pelas coisas ocultas, pelo esoterismo, ou, talvez, pelos efeitos de algum sonho perturbador. Enfim, por algo que de alguma forma lhe diga que existem forças superiores que atuam na vida das pessoas. Denota percepção das próprias necessidades espirituais e sentimento religioso. Representa a atividade mental intuitiva; a sensibilidade aflorada, a sabedoria e o mistério, os planos futuros, os estudos, o silêncio e a espera."
    },
    3: {
        "image": "https://i.ibb.co/ZpYxKKCK/3-A-Imperatriz.jpg",
        "titulo": "ARCANO PESSOAL 3 - A IMPERATRIZ ou A EMPERATRIZ",
        "descricao": "Significa criatividade, produtividade, maternidade, abundância, boas colheitas, êxito em um ambiente seguro e isento de perigos. Fertilidade tanto mental como física. Indica uma fase da vida mais ligada às coisas terrenas. Um casamento, ou mesmo o nascimento de uma criança podem estar prestes a acontecer. A Imperatriz mostra ainda o êxito nas empresas, e nos empreendimentos, se a pessoa for firme e reta nos pensamentos e ações. Representa o poder da imaginação, a visualização criativa, as emoções saudáveis e o amor; a materialização do desejo; comunicação, inovação, fertilidade, expansão e crescimento."
    },
    4: {
        "image": "https://i.ibb.co/pjLnJvFZ/4-O-Imperador.jpg",
        "titulo": "ARCANO PESSOAL 4 - O IMPERADOR ou O EMPERADOR",
        "descricao": "Significa liderança, atividade mental, dominação, domínio, paternidade. Ditadura; paixão, mas sempre controlada pela inteligência. É a majestade e o poder. Mostra manifestação de autoridade ou necessidade de consulta a uma autoridade ou superior hierárquico. Confronto com o princípio paternal, tanto no seu aspecto positivo quanto negativo. Representa o poder e a autoridade, a faculdade da razão, a lógica e o raciocínio indutivo; atividade, força e poder; a realidade estruturada e lógica, a disciplina, o anseio por estabilidade e seriedade; os planos seguros."
    },
    5: {
        "image": "https://i.ibb.co/4whHbnMy/5-O-Papa.jpg",
        "titulo": "ARCANO PESSOAL 5 - O PAPA ou O HIEROFANTE",
        "descricao": "Significa ortodoxia, apego às formas externas, ao convencional, ao credo e ao ritual. Tradicionalismo; necessidade de seguir as normas socialmente aceitas; disposição para o dever, a consciência, a generosidade, o perdão, a compaixão e a busca por respostas de ordem filosófica. O Hierofante pode surgir na forma de um psicoterapeuta, um conselheiro, um mestre ou mentor espiritual a quem nos dirigimos em busca de auxilio e orientação. Pode estar indicando que há necessidade de começar a buscar algumas respostas de ordem filosófica. Esse questionamento pode se traduzir no estudo aprofundado de alguma filosofia, ou de um sistema religioso, ou crença, ou mesmo na forma de um profundo comprometimento com relação ao sentido da vida. Representa a compreensão racional das coisas percebidas intuitivamente; as trocas de experiências para aprender e ensinar, as mudanças, a responsabilidade e a moralidade."
    },
    6: {
        "image": "https://i.ibb.co/CpxBP6dk/6-Os-namorados.jpg",
        "titulo": "ARCANO PESSOAL 6 - OS ENAMORADOS ou OS AMANTES",
        "descricao": "Significa escolha, eleição, tentação, atração. A luta entre o sagrado e o profano nas relações amorosas. Harmonia dos aspectos interior e exterior da vida; amor puro na sua expressão mais elevada; altruísmo. No mundo divino é a ciência do bem e do mal; no mundo intelectual é o equilíbrio da necessidade e da liberdade; no mundo físico é o antagonismo das forças naturais, o encadeamento das causas aos efeitos. Indica necessidade de escolhas, quase sempre no plano amoroso. Pode também indicar a necessidade de estabilizar as emoções. Representa as escolhas seletivas, as faculdades discriminativas da mente; a busca pelo equilíbrio e estabilidade emocional; as uniões, as relações e situações felizes."
    },
    7: {
        "image": "https://i.ibb.co/qvzb51v/7-O-carro.jpg",
        "titulo": "ARCANO PESSOAL 7 - O CARRO",
        "descricao": "Significa triunfo, êxito, vitória. Controle sobre as forças da natureza. Recuperação da saúde, vitória sobre as penúrias econômicas ou sobre inimigos de qualquer tipo. É o arcano que representa o alcance de algo grande; conflito e luta que, por sua vez, resultam em crescimento e fortalecimento da personalidade. Pode também significar viagens agradáveis e cômodas. Representa poder e vontade; triunfo, avanço e progresso; novas experiências, confiança, novidades, agilidade."
    },
    8: {
        "image": "https://i.ibb.co/xK8pscqY/11-a-justi-a.jpg",
        "titulo": "ARCANO PESSOAL 8 - A FORÇA",
        "descricao": "A Força, como Arcano Pessoal, representa a necessidade de confrontar desafios com inteligência e sabedoria. A pessoa deve lidar de maneira equilibrada com aspectos práticos e espirituais da vida, relaxar e acreditar em suas capacidades, usando seu carisma e influência positivamente."
    },
    9: {
        "image": "https://i.ibb.co/Ng7Kmyw2/9-heremita.jpg",
        "titulo": "ARCANO PESSOAL 9 - O EREMITA ou O HERMITÃO",
        "descricao": "O Eremita, como Arcano Pessoal, encoraja a viver uma vida de reflexão e autoconhecimento. A pessoa deve buscar a serenidade em seu próprio espaço, evitar a dependência dos outros, e transmitir sabedoria, sempre atenta para não se doar em excesso, lembrando que cada coisa tem seu tempo."
    },
    10: {
        "image": "https://i.ibb.co/0j3vY6c/10-Roda-da-fortuna.jpg",
        "titulo": "ARCANO PESSOAL 10 - A RODA DA FORTUNA",
        "descricao": "Significa êxito, golpe de sorte inesperado; mudança para melhor. Evolução favorável, segundo as leis do acaso; prenuncia alguma mudança brusca na vida, que tanto pode ser boa como ruim. De qualquer forma, a virada da roda sempre traz o crescimento e inaugura uma nova fase da vida. Representa a riqueza, as trocas favoráveis e a expansão; mudanças e boa fortuna; adverte sobre o tempo e a instabilidade, a falta de planos e a lei do retorno; indica que é tempo de aprender para crescer."
    },
    11: {
        "image": "https://i.ibb.co/wNGxwn8f/8-A-justi-a.jpg",
        "titulo": "ARCANO PESSOAL 11 - A JUSTIÇA",
        "descricao": "Significa força de caráter; o poder espiritual vencendo o poder material e as forças impulsivas das paixões físicas e emocionais. O amor triunfando sobre o ódio. Vitória da natureza superior sobre os desejos mundanos e carnais; uma situação onde a colisão com o leão interior é inevitável, em que a administração bem conduzida da própria raiva e de todas as emoções é altamente benéfica. A coragem, a força e a autodisciplina são necessárias para dominar a situação. Representa a energia que atua transformando a matéria; a força da mente e o domínio sobre o ambiente."
    },
    12: {
        "image": "https://i.ibb.co/XZJFJQNK/12-Enforcado.jpg",
        "titulo": "ARCANO PESSOAL 12 - O PENDURADO ou O ENFORCADO",
        "descricao": "Significa renúncia ou sacrifício por motivos superiores; desenvolvimento das faculdades psíquicas; domínio da tentação material; transformação da personalidade através da renúncia ou do sacrifício; necessidade do sacrifício voluntário com o propósito de atingir algo muito mais valioso. Representa a abnegação e o sacrifício voluntário por uma causa justa."
    },
    13: {
        "image": "https://i.ibb.co/qLt8BTmY/13-Morte.jpg",
        "titulo": "ARCANO PESSOAL 13 - A MORTE",
        "descricao": "Significa transformação, mudança e destruição seguidas de renovação; morte de uma parte de si, para o nascimento de novas ideias e de novas oportunidades; uma transformação inevitável, um renascimento do ser interior, desde que se consiga abrir mão da parte de nós que não somos mais. Se essa experiência será dolorosa ou não, vai depender da nossa capacidade em aceitar e reconhecer a necessidade dos fechamentos. Representa as transformações profundas que a vida exige de nós; renovação e mudanças radicais."
    },
    14: {
        "image": "https://i.ibb.co/0Jt0y2c/14-Temperan-a.jpg",
        "titulo": "ARCANO PESSOAL 14 - A TEMPERANÇA",
        "descricao": "Significa moderação, adaptação, compreensão, cooperação e trabalho em harmonia com os demais; boa administração; o que imagina ocorrerá; conseguirá combinações de êxito; paz interior; necessidade de um redirecionamento no fluxo dos sentimentos e dos relacionamentos. Representa as provas a serem superadas e o otimismo e a confiança necessários para isso; adaptação."
    },
    15: {
        "image": "https://i.ibb.co/0Jt0y2c/15-O-diabo.jpg",
        "titulo": "ARCANO PESSOAL 15 - O DIABO",
        "descricao": "(O Diabo)."
    },
    16: {
        "image": "https://i.ibb.co/0Jt0y2c/16-A-torre.jpg",
        "titulo": "ARCANO PESSOAL 16 - A TORRE",
        "descricao": "(A Torre)."
    },
    17: {
        "image": "https://i.ibb.co/0Jt0y2c/17-A-estrela.jpg",
        "titulo": "ARCANO PESSOAL 17 - A ESTRELA",
        "descricao": "Significa inspiração, visão, esperança, idealismo; ajuda desinteressada; dons espirituais em desenvolvimento; grande amor em evidência; esperança e fé em meio às atribulações; renascimento da alegria e do amor; influência, ascendência, criatividade, contato com alguma pessoa que trará inspiração. Representa ideia ou conceito de esperança; caminhos abertos, reinício, ação e projetos favoráveis."
    },
    18: {
        "image": "https://i.ibb.co/0Jt0y2c/18-O-lua.jpg",
        "titulo": "ARCANO PESSOAL 18 - A LUA",
        "descricao": "Significa inspiração, imaginação, intuição; desenvolvimento das faculdades psíquicas latentes; viagem astral; o mundo subconsciente dos sonhos; as trevas; um período de confusão, de flutuação e de incertezas. Representa o inconsciente misterioso e oculto; inimigos ocultos, feitiçaria, escuridão, medo, intrigas e fofocas."
    },
    19: {
        "image": "https://i.ibb.co/0Jt0y2c/19-O-sol.jpg",
        "titulo": "ARCANO PESSOAL 19 - O SOL",
        "descricao": "Significa paz, amor e felicidade; uma vida bem vivida; um trabalho bem feito; despertar e renovação; assuntos legais favoráveis; alegria e prosperidade; cumulação no plano espiritual; um período de clareza, dinamismo e confiança renovada. Representa a luz presente em cada ser humano, sua sabedoria, generosidade, confiança e caráter; saúde e bem-estar."
    },
    20: {
        "image": "https://i.ibb.co/0Jt0y2c/20-O-julgamento.jpg",
        "titulo": "ARCANO PESSOAL 20 - O JULGAMENTO",
        "descricao": "Significa renascimento de uma nova vida; que coisas maravilhosas vão ocorrer; poderá vislumbrar o que lhe prepara o futuro; transformação; verá tudo sob uma nova luz; rompimento com o convencional; propõe um período de recompensas pelos esforços empreendidos anteriormente. Representa o julgamento ou síntese que permitem a compreensão da realidade final e o transcender da mente; aproveitar as experiências passadas, renascer para vida nova; troca de ideias, popularidade, fama."
    },
    21: {
        "image": "https://i.ibb.co/0Jt0y2c/21-O-mundo.jpg",
        "titulo": "ARCANO PESSOAL 21 - O MUNDO",
        "descricao": "Significa liberdade para ir em qualquer direção que desejar; conclusão de um trabalho bem feito; triunfo em qualquer coisa que se empreenda; um período de realizações e de totalização; o momento do sucesso, da finalização positiva de um processo ou de uma questão; o instante de alcançarmos um objetivo, de atingirmos um ideal pelo qual lutamos durante muito tempo. Representa os poderes paranormais, a dominação sobre as leis físicas e a matéria; sucesso, viagens, plenitude."
    },
    22: {
        "image": "https://i.ibb.co/0Jt0y2c/22-O-louco.jpg",
        "titulo": "ARCANO PESSOAL 22 - O LOUCO",
        "descricao": "Significa decisão importante; encontrar-se diante de uma escolha que deve ser decidida com cuidado, mas também com coragem e, sobretudo, atendendo a intuição e aos impulsos interiores; anuncia o advento de um novo capítulo da vida. Existe o risco, mas existe também o desejo de saltar no desconhecido. Representa as inteligências sobre-humanas, a espontaneidade, o espiritual atuando no material, o risco."
    },
    23: {
        "image": "https://i.ibb.co/Ngcwzmq3/23-O-LAVRADOR.png",
        "titulo": "Arcano 23 - O LAVRADOR (Senhor/Rei do Bastão/Rei de Paus/k de Paus)",
        "descricao": "Aparece um aspecto da personalidade que vai gerar novas ideias; qualidades de liderança, bondade e honestidade. É o símbolo do poder adquirido pelo mérito e pelo trabalho, sendo emblema de proteção das pessoas bem colocadas. Representa autoconfiança, motivação, empreendedorismo, sabedoria e convicção; respeitabilidade e amizades. Risco: inflexibilidade e intolerância."
    },
    24: {
        "titulo": "Arcano 24",
        "descricao": "É símbolo de posição elevada; demonstra a força da imaginação, da constância e da objetividade; momento de oferecer e receber aconchego e proteção. Representa a ação desejada, o plano criativo; o feminino atraente e inteligente; crescimento, atividade, firmeza e amor pela vida. Risco: vaidade e orgulho."
    },
    25: {
        "titulo": "Arcano 25",
        "descricao": "Significa partida, mudanças, fuga, dissensão, separação, abandono, início ou final de uma situação importante; o símbolo dos altos empregos secundários, da luta para conquistar uma posição, do poder adquirido pelas lutas; momento de desenvolver as qualidades exuberantes, aventureiras e voláteis contidas em si. Representa a ação necessária no plano formativo; mudança de residência, de cidade, de situação e modo de vida; entusiasmo. Risco: tensão, euforia, exibicionismo, impaciência."
    },
    26: {
        "titulo": "Arcano 26",
        "descricao": "Significa curiosidade, entusiasmo; que é hora de identificar os lampejos criativos dentro de si e ser audacioso. Esse momento quase sempre se manifesta na forma de uma vaga sensação de insatisfação, mas que não chega a justificar uma mudança radical. Representa ação imediata no plano material; chegada de boas notícias, oportunidade, entusiasmo e aventura, bem como possibilidade de viagens. Risco: impulsividade, inexperiência levando a maus resultados."
    },
    27: {
        "titulo": "ARCANO 27 – O INESPERADO",
        "descricao": "Representa situações opressivas em seu limite; falta de perspectiva, fardo pesado, excesso de responsabilidades, sobrecarga, tensões e preocupações, desentendimentos, traições, falsidades e hipocrisias; necessidade de mudar a energia; final de uma fase."
    },
    28: {
        "image": "https://i.ibb.co/mr9TXZQH/27-O-INESPERADO.png",
        "titulo": "Arcano 28",
        "descricao": "Empreendimentos científicos ou misteriosos, cujo sucesso depende de muita prudência e discrição; viagens perigosas; surpresas; atraso, suspensão, adiamento, demora, obstáculo, contrariedade. Representa o poder da informação e da cultura, força física ou psíquica; conhecimentos especiais; atitude defensiva, medo de se machucar e sofrer que leva a manter uma situação que não funciona mais; desconfiança, recusa de novidades que leva a fechar-se em si. Persistência e vigilância. Risco de virar um \"mártir\"."
    },
    29: {
        "titulo": "Arcano 29",
        "descricao": "Significa rapidez e fluidez dos impulsos criativos; que o sucesso da sua meta está ao seu alcance e próximo; um período de ação depois de muita espera e luta; novas ideias que trarão benefícios; campo, agricultura, bens imóveis, divertimento, alegria, paz, tranquilidade; viagens por causa de dinheiro e de grandes negócios, felicidade certa; necessidade de equilibrar o orçamento. Representa a percepção dos sentimentos das outras pessoas; o imprevisto e a rapidez de ação; notícias imprevistas."
    },
    30: {
        "titulo": "Arcano 30",
        "descricao": "Significa bravura e muita pressão no trabalho ou em outros aspectos da vida. Representa o valor e o prazer em riscos e atividades perigosas que resultam em estímulo; atividades arriscadas; defesa do interesse mediante intransigência, ameaças e concorrência. Equilibrar a força defensiva, a fim de obter vitórias em seus pontos de vista. Risco de se fixar só na defensiva."
    },
    31: {
        "titulo": "Arcano 31",
        "descricao": "O sucesso nos empreendimentos depende de vontade, firmeza e perseverança. Representa esforços compensados, vitória depois da luta; reconhecimento, conquistas e sucesso. Triunfo pela perseverança e exemplo. Risco de se tornar orgulhoso."
    },
    32: {
        "titulo": "Arcano 32",
        "descricao": "Pressagia concurso de circunstâncias favoráveis ao êxito das empresas, se o consulente não exceder o fim a que se propõe; energias opostas criando agitação e inquietude; luta contra o dragão da realidade material para atingir os objetivos. Representa luta pela vida e poder, competição, respeito pelos outros; desafio pondo à prova as habilidades. Contendas, disputas, embates, espírito esportivo e confronto de ideias. Risco de instabilidade nos ímpetos."
    },
    33: {
        "titulo": "Arcano 33",
        "descricao": "Significa um período de recompensa pelos esforços empreendidos; realização do sucesso esperado; empresas sérias e estáveis; associação, aliança, reunião, contrato, êxito, adiantamento; momento de desfrutar dos resultados do trabalho. Representa o fim de um trabalho bem feito e a satisfação proporcionada, ambientes e sensações agradáveis; boa comunicação, alegria, sociabilidade. Estabilidade e realização; o valor das pequenas conquistas. Risco de desprezar o valor das pequenas conquistas."
    },
    34: {
        "titulo": "Arcano 34",
        "descricao": "Denota começo de êxito nos empreendimentos, inovações felizes, espírito de invenção; poderá receber ajuda de alguém de sua confiança; bases firmes e os negócios tendem a prosperar. Representa a união que cria a força; criatividade e associações férteis, visão de longo alcance; a ética pessoal. A virtude está em se reconhecer o que é necessário para seguir em frente."
    },
    35: {
        "titulo": "Arcano 35",
        "descricao": "Significa o equilíbrio, ou desequilíbrio, dos ímpetos; grande capacidade e intuição; formulação de um novo projeto, de um objetivo ou de uma ideia; o futuro parece brilhante, mas guarda seus segredos e mistérios. Representa o poder que se manifesta como cooperação e ajuda; a dualidade que se manifesta como cooperação e assistência, mas que traz o componente da indecisão, da apatia; dividir para multiplicar. Risco de se tornar arrogante."
    },
    36: {
        "image": "https://i.ibb.co/mCQc244R/36-A-INICIA-O.png",
        "titulo": "Arcano 36 - A INICIAÇÃO",
        "descricao": "Representa a força criativa propulsora das novas ideias, a inspiração, a determinação e a coragem; novos horizontes e a disposição para arriscar-se; os estágios iniciais de um novo empreendimento ou o nascimento de algo ou de uma criança. Risco de inflexibilidade."
    },
    37: {
        "titulo": "Arcano 37",
        "descricao": "O controle emocional. É o momento de experimentar um aspecto ambivalente da própria personalidade, ou seja, o conselheiro, o ouvinte, aquele que pode curar os outros com suas palavras e carinho. Representa o plano arquetípico das emoções e sentimentos; a força dos sentimentos espirituais na alma; o fluir dos sentimentos; a sensibilidade, a honestidade e a generosidade masculinas; autoajuda. Risco de desonestidade e hipocrisia masculina."
    },
    38: {
        "titulo": "Arcano 38",
        "descricao": "Maturidade emocional. É o momento de encontrar-se com o profundo, desconhecido e paradoxal mundo dos sentimentos que traz dentro de si; anuncia justiça, favores e proteção; o agente catalisador dos sentimentos mais profundos. Representa o plano arquetípico das emoções estéticas, o plano criativo e a inteligência ativa feminina; a espera para obter clareza. Risco de preguiça e pouca afabilidade feminina."
    },
    39: {
        "titulo": "Arcano 39",
        "descricao": "É tempo de experimentar a incrível e mágica dimensão do amor, a conexão com as emoções; indica uma possível proposta de casamento, ou mesmo o momento de se apaixonar; uma proposta de trabalho, ou o envolvimento com ideais mais elevados. Representa as emoções e os sentimentos no plano formativo; chegada de novas amizades e afeições; reconciliação, cordialidade e paz. Risco de abuso de confiança."
    },
    40: {
        "titulo": "Arcano 40",
        "descricao": "É indício de algo novo no plano afetivo, que pode ser um relacionamento ou uma nova perspectiva emocional dentro de um relacionamento existente, ou até mesmo o nascimento de uma criança. Representa as emoções no plano do desejo e temor; proposta amorosa e oferta afetuosa; reconciliação, consideração e promoção. Sensibilidade emocional. Risco de sedução e zombaria."
    },
    41: {
        "titulo": "Arcano 41",
        "descricao": "É a experiência da felicidade desejada; um período de muito contentamento e de harmonia permanente nos domínios do coração; realização das suas esperanças e sonhos; vida feliz; muitas simpatias. Representa o sucesso no nível emocional e dos sentimentos; a felicidade familiar compartilhada; boa reputação e um lar feliz. A saciedade que leva á plenitude da felicidade pela autorrealização. Risco de se tornar dependente dos outros."
    },
    42: {
        "titulo": "Arcano 42",
        "descricao": "Os seus desejos poderão agora ser realizados; um período de satisfação e alegrias, de realizações de sonhos e projetos; fortuna, honras, glória e reputação; vitória, êxito, ganho, triunfo, prosperidade, lealdade, boa-fé, franqueza, verdade. Representa a felicidade, o bem-estar e a segurança material; alegria de viver e o desfrutar do êxito. Risco de excessos e luxúria, escapismo e fuga."
    },
    43: {
        "image": "https://i.ibb.co/TDyZw7TV/43-Alucina-o.png",
        "titulo": "ARCANO PESSOAL 43 -  Alucinação",
        "descricao": "É a necessidade de buscar um sentido para a vida e para suas relações amorosas; necessidade de despertar e desistir de alguma coisa; excessivo interesse pelos prazeres que pode levar a escândalos amorosos; paixões violentas, divórcio, mau casamento, sedução. Representa a busca espiritual pelo abandono do material; partida difícil. A indolência e contrariedade; hora de perceber qual é o seu papel na relação. Risco de abandono cruel."
    },
    44: {
        "titulo": "Arcano 44",
        "descricao": "É reflexão, pensamento, talentos; uma situação emocional em que existem muitas possibilidades aparentes, mas o indivíduo está diante do desafio de optar e agir em termos realistas para que aquelas potencialidades possam se manifestar. Representa megalomania e ilusões; a realidade onírica, fantasias e êxito de pouco v"
    },
    45: {
        "titulo": "Arcano 45",
        "descricao": "É a felicidade que vem do passado; o prazer. Possível encontro ou reencontro com pessoa de significado, ou o retorno de um amor antigo, de um sonho acalentado há muito que poderá ser realizado num futuro próximo. Ser feliz por si mesmo; entregar-se ao momento e ser feliz. Representa ânsia pelo passado, pela infância, com recordações felizes, paz interior por aceitação do passado; sonhos. Risco de apego ao passado que traz melancolia, ou de buscar o prazer nos outros."
    },
    46: {
        "titulo": "Arcano 46",
        "descricao": "É final de uma relação ou amizade com sofrimento; remorso; algo não deu certo, uma possível traição abrindo espaço para a tristeza e o arrependimento; separação num relacionamento, mas que pode não significar um rompimento definitivo. Representa a alegria perdida, tristezas, lamentações e prazeres obscuros; despedida dolorosa, amargura, depressão, fracasso e resignação. Frustração e arrependimento."
    },
    47: {
        "titulo": "Arcano 47",
        "descricao": "O prazer excessivo que costuma conduzir ao cansaço e ao desejo de coisas ainda maiores, talvez impossíveis de alcançar; aparente inocência, mas com um aguilhão desagradável escondido exigindo moderação nas relações e em tudo o que tenha a ver com as emoções. Representa aborrecimento e depressão, insatisfação e traições; inconstância nos sentimentos e falta de motivação, apatia, mau humor e ciúmes. Ostentação e saciedade com risco de tédio."
    },
    48: {
        "titulo": "Arcano 48",
        "descricao": "Êxito, começo de um novo estilo de vida, de um novo relacionamento, o nascimento de uma criança ou qualquer outra situação promissora de realização emocional. Porém, cada uma dessas situações é também um princípio, uma iniciação em níveis mais profundos das experiências do coração e o indício de novas descobertas para o futuro. Representa abundância, amizades, alegria, diversão, celebrações e sucesso; gratidão. Risco de se tornar autossuficiente e dissimular os sentimentos."
    },
    49: {
        "titulo": "Arcano 49",
        "descricao": "Abundância, equilíbrio emocional, amizades e celebração. Entendimento, amizade profunda ou amor; início de um relacionamento; também uma reconciliação, um encontro ou um acordo comercial; quase sempre sugere uma relação entre duas pessoas; poder de atração. Representa amor, afeição e amizade; união afetiva ou casamento; harmonia. Risco de dependência emocional."
    },
    50: {
        "titulo": "Arcano 50",
        "descricao": "Início de coisas: amor, alegria ou saúde. Representa o poder dos sentimentos; amor, abundância, alegria e prazer; a escolha certa da oportunidade que gera satisfação e realização. Novas emoções envolvendo os relacionamentos em geral, renovando-os. Risco de cegueira e instabilidade emocional."
    },
    51: {
        "titulo": "Arcano 51",
        "descricao": "Significa maturidade e sabedoria, confiança; um conselheiro confiável; momento de encontrar dentro de si o dom ambivalente da liderança e da estratégia; o arrojo intelectual e a inspiração para desenvolver novos projetos. Representa o pensamento organizado e ideias claras e objetivas; espirituosidade, perspicácia, versatilidade; autoridade masculina enérgica. Risco de intelectualismo excessivo, desumanidade e cinismo masculino."
    },
    52: {
        "titulo": "Arcano 52",
        "descricao": "Momento de se defrontar com sua própria dimensão obstinada e sua fé inabalável nos altos propósitos e ideais. Esses ideais, altivos e nobres, irão contribuir para o aperfeiçoamento da consciência e a qualidade da própria vida. Será preciso enxergar onde os problemas estão sendo criados para si mesmo ao exigir uma perfeição exagerada para si e para os outros. Representa o plano criativo ordenado pelo pensamento racional indutivo – a razão; independência, inteligência e intelecto femininos. Risco de ressentimento e dureza intelectual feminina."
    },
    53: {
        "titulo": "Arcano 53",
        "descricao": "É momento de se preparar para eventuais mudanças repentinas em sua vida deixando de lado os antigos padrões existentes. Tais mudanças podem acontecer com uma pessoa que aparece trazendo a inquietação, o fascínio e a tendência para o rompimento, ou a concepção de uma nova ideia, ou projeto, que surge para quebrar antigas formas de pensamento, ou ainda, alguém que se oponha aos seus planos ou pensamentos. Representa a sequência ordenada do pensamento lógico no plano formativo; imprevisibilidade, controvérsia, rigor, hostilidade e agressividade. Contundência, impetuosidade e atropelo."
    },
    54: {
        "titulo": "Arcano 54",
        "descricao": "Momento de confrontar-se com a curiosidade infantil e a predisposição maliciosa para a fofoca e o mexerico. Possibilidade de vir a se tornar vítima da intriga dos outros ou ter propensão para se envolver em pequenas disputas. Representa o pensamento aproximado na verificação do plano material; espionagem, vigilância; a discórdia semeada e a crítica esclarecedora. Defensividade."
    },
    55: {
        "titulo": "Arcano 55",
        "descricao": "Finalização de uma situação difícil; pode ser dolorosa, mas, pelo menos o problema será encarado de frente com honestidade, para que um futuro com muito menos conflitos possa começar. A lição já se completou, e tanto a situação econômica como a saúde tendem a melhorar. Representa a ruína total e irreversível; desolação, o ponto final insuportável. Um pedido de ajuda pode ser atendido. Hora de finalizar uma ideia, um processo, uma situação que se esgotou."
    },
    56: {
        "titulo": "Arcano 56",
        "descricao": "Um período de muita ansiedade e dúvidas com relação ao futuro. É importante examinar e identificar de onde surge a culpa por trás dos temores, em vez de se deixar escravizar por ela. Representa crueldade, desespero, preocupações, tristeza e depressão; consciência culpada, arrependimento, abatimento, tormento, insônia e medo. Pede paciência e resignação."
    },
    57: {
        "titulo": "Arcano 57",
        "descricao": "Uma situação de dificuldade e quase impossibilidade de agir por medo das consequências; uma decisão se faz necessária, com muita prudência. Representa força paralisada, impossibilidade de ação, indecisão; confusão mental e autossabotagem; racionalidade sem emoção; um período de crises finalizando. Auto-aprisionamento mental."
    },
    58: {
        "titulo": "Arcano 58",
        "descricao": "Momento de agir com muita diplomacia evitando os confrontos diretos para preservar ao máximo as próprias forças; pode acarretar uma desagradável sensação de falsidade e hipocrisia, mas a vida assim o exige; seus planos poderão não dar resultados positivos ou não estão dando resultados como esperava. Representa esforço inútil; falsidade, impostura, fuga; enganar-se para conseguir algo. Futilidades e subterfúgios; jogos mentais, uso de artifícios mentais; presunção."
    },
    59: {
        "titulo": "Arcano 59",
        "descricao": "Período onde a capacidade de compreensão da mente ajuda a diminuir a dificuldade e a liberar a ansiedade provocada anteriormente para efetuar uma passagem mais serena. Representa a procura de novos objetivos; o progresso, o sucesso merecido, as viagens; novas experiências, transformação hesitante; um terreno novo; cautela. O aprendizado da ciência mental; afastar-se do problema para vê-lo em perspectiva. Risco de vitimização."
    },
    60: {
        "titulo": "Arcano 60",
        "descricao": "Necessidade de se encarar as próprias limitações e de reconhecer que a vida deve ser vivida dentro dos limites das próprias capacidades. Representa derrotas, traições e aflições; infâmia e perfídia; o lado negro extrapolado. A derrota, tanto a sua quanto do seu adversário. Risco de humilhar os outros tendo-os como adversários."
    },
    61: {
        "titulo": "Arcano 61",
        "descricao": "Período de introversão, silêncio e recuperação das forças para enfrentar os novos desafios; a situação tende a melhorar. Representa um período de descanso, uma trégua e um tempo de retiro para recuperação à espera do momento oportuno. A trégua necessária para alcançar a paz mental. Hora de questionar quais dos sacrifícios feitos foram importantes; meditar. Risco de procrastinação."
    },
    62: {
        "titulo": "Arcano 62",
        "descricao": "Conflito, dor e separação; pequenas brigas podem levar a desgostos sérios; alguém tem que começar a perdoar; mais vale que seja você. Representa dor e sofrimento, infortúnio e privação; sentimentos feridos. Tristeza, sacrifícios necessários."
    },
    63: {
        "titulo": "Arcano 63",
        "descricao": "Um estado de tensão, no qual existe uma recusa tácita em enfrentar uma situação iminente de conflito; indecisão na hora de definir opções. Representa um período de paz com estagnação; dilema e análise. Desequilíbrio mental; não é momento de decidir. Risco de impasse."
    },
    64: {
        "titulo": "Arcano 64",
        "descricao": "A emergência de um novo conceito dentro de um conflito; poderes mentais despertando; isso significa uma mudança na vida da pessoa. Representa o poder da mente e da razão; capacidade para o triunfo, compreensão, resolução e prontidão; a hora chegada. Nova maneira de pensar; nova oportunidade de usar a mente. Risco de racionalidade excessiva; mente astuciosa."
    },
    65: {
        "titulo": "Arcano 65",
        "descricao": "Momento de aceitar os desafios materiais da vida; canalização da autoconfiança e do aperfeiçoamento no processo de realização material da própria pessoa; boa posição nos negócios. Representa a inteligência masculina para o sucesso; a sensação auditiva; solidez, estabilidade e tino comercial; o rei de todos os recursos, o investidor. Risco de se tornar controlador."
    },
    66: {
        "titulo": "Arcano 66",
        "descricao": "Momento de aprender mais a respeito da própria sensualidade; de compreender o valor do corpo e a importância dos prazeres que preservam e enriquecem a vida; de aprender a preservar seus recursos materiais, estabelecendo condições de vida seguras e estáveis, administrando e economizando dinheiro e esforços. Representa a inteligência feminina atuando no plano criativo; a sensação visual; dinheiro, constância, fidelidade, coragem, fertilidade, senso familiar; habilidade e competência no rumo certo. Cuidado, nutrição e proteção. Risco de mimar demais os seus \"protegidos\"."
    },
    67: {
        "titulo": "Arcano 67",
        "descricao": "Momento de desenvolver aquela dimensão da personalidade capaz de aceitar com serenidade e firmeza quaisquer tarefas de caráter cotidiano; dedicação, lealdade e firmeza de atitudes; decisão e ação firme; motivação constante; êxito, conquista de fortuna; paz e tranquilidade final. Representa o plano formativo na sensação do olfato e do paladar; a perseverança nas ideias e ações que geram dinheiro; recebimento de ofertas. Cauteloso e observador, sabe o que deseja."
    },
    68: {
        "titulo": "Arcano 68",
        "descricao": "O acúmulo de energia a ser utilizada na realização de projetos materiais e para preencher as necessidades do corpo; aparece na forma de pequenas quantias de dinheiro que devem ser poupadas, ao invés de serem gastas inutilmente, ou surge um passatempo que pode se tornar uma profissão altamente lucrativa; abertura para novas ideias e visão das oportunidades surgindo. Representa o plano material na sensação do tato; oportunidade surpreendente e valiosa e proposta concreta e útil; observação e estudo."
    },
    69: {
        "image": "https://i.ibb.co/HTkmxP9C/69-O-AZAR.png",
        "titulo": "ARCANO PESSOAL 69 -  O AZAR",
        "descricao": "Período de muita satisfação e segurança e a consciência de que realizou algo permanente para ser passado adiante; situação econômica próspera; sugere partilhamento de herança de família, ou talvez um momento de realização artística; perpetuação de uma coisa boa. Representa a posse do segredo da riqueza; plenitude e riqueza. Risco de opulência."
    },
    70: {
        "titulo": "Arcano 70",
        "descricao": "Período de autossatisfação justificada em vista de tudo aquilo que se conseguiu. Representa riqueza material e sucesso econômico; vislumbre, golpe de sorte, lucro e abundância. O ganho pelos feitos do esforço no trabalho. Risco de autossuficiência."
    },
    71: {
        "titulo": "Arcano 71",
        "descricao": "Momento em que o indivíduo representa o papel do aprendiz dedicado que se empenha bravamente para adquirir e desenvolver um novo ofício; um talento recém descoberto que vale a pena ser trabalhado e desenvolvido; em termos mais práticos, um passatempo pode se transformar numa profissão. Representa as tarefas sistemáticas, o esforço dirigido e o aprendizado; início promissor. A prudência, a repetição das práticas básicas confirmadas."
    },
    72: {
        "titulo": "Arcano 72",
        "descricao": "Momento de tomada de decisão; ponderação e cautela; energia para um novo projeto; fortuna adquirida pelo trabalho pessoal. Representa o amadurecimento e a paciência; \"devagar e sempre\". Escolher o momento certo de tomar a decisão; de escolher entre investir mais ou se contentar com que já colheu. Risco de apegar-se ao que já conquistou, e perder."
    },
    73: {
        "titulo": "Arcano 73",
        "descricao": "Uma situação de oferecimento, tanto financeiro como pessoal; será levado a oferecer sua bondade, ou receber a generosidade dos outros; momento de recuperar a autoconfiança e a fé na vida; coisas boas, possível ascensão e ambiente feliz; desfrute os bons resultados do seu trabalho. Representa surpresas agradáveis, presentes e filantropia – o propósito vale a pena; generosidade e disposição para ajudar – caridade; tolerância e compreensão. Sucesso. Risco de manipulação pela caridade praticada em favor do ego."
    },
    74: {
        "titulo": "Arcano 74",
        "descricao": "Um período de dificuldades financeiras, ou até mesmo grandes perdas; pode vir acompanhado pela perda da autoconfiança; é muito importante reagir a esse desafio positivamente; não se deixe levar pelo orgulho; tudo passa inclusive esse momento. Representa ruína econômica, desemprego e pobreza; crise, obstáculos e privações. Preocupação; momento de refletir sobre as reais necessidades."
    },
    75: {
        "titulo": "Arcano 75",
        "descricao": "Momento favorável; possíveis aquisições ou herança; capacidade de trabalho e de acúmulo de posses. Representa o poder econômico e a prosperidade. Momento de estabilizar as posses dos recursos para conservar. Risco de ganância."
    },
    76: {
        "titulo": "Arcano 76",
        "descricao": "Período de sucesso inicial em algum empreendimento; talvez um projeto comece a dar lucro, ou mesmo uma obra literária ou artística que atinja o sucesso; prêmio, reconhecimento do trabalho e do talento; fortuna por empresas habilmente dirigidas, pelo trabalho e pelo gênio. Representa o trabalho material e a construção; o progresso e os holofotes. Sucesso pelo trabalho em equipe. Risco de discrepâncias pelo trabalho."
    },
    77: {
        "titulo": "Arcano 77",
        "descricao": "Período de disponibilidade de recursos financeiros e de energia para a realização de novos projetos; é necessário que esteja disposto a aplicar seu capital e a assumir riscos ao invés de economizar para uma possibilidade futura; um momento favorável para todos aqueles que sabem lidar com dinheiro, ou fortuna dividida, porém, probabilidade de associação produtiva. Representa as trocas harmoniosas e favoráveis; flexibilidade. Adaptação para lidar bem com os recursos conquistados, principalmente frente a mudanças."
    },
    78: {
        "titulo": "Arcano 78",
        "descricao": "Possibilidade de realização material; disposição de energia à execução de um trabalho; início de prosperidade ou aventuras bem sucedidas; o dinheiro pode surgir de repente na forma de uma herança ou jogo. Representa a grande oportunidade da concretização do plano material e da riqueza; a percepção sensorial. Novas habilidades; despertar de novos talents. Risco de transformar tudo em obrigação."
    },
    79: {
        "titulo": "Arcano 79",
        "descricao": "Reinício de uma atividade; novo momento; nova vida."
    },
    80: {
        "titulo": "Arcano 80",
        "descricao": "Reportar-se ao"
    },
    81: {
        "titulo": "Arcano 81",
        "descricao": "Poderá haver problemas com a justiça; ou da lei de causa e efeito."
    },
    82: {
        "titulo": "Arcano 82",
        "descricao": "Poderá servir de escada para os outros, voluntária ou involuntariamente."
    },
    83: {
        "titulo": "Arcano 83",
        "descricao": "Associação intelectual ou cultural; progresso."
    },
    84: {
        "titulo": "Arcano 84",
        "descricao": "Trabalhar com e para o povo – político, filantropo ou humanitário."
    },
    85: {
        "titulo": "Arcano 85",
        "descricao": "Significa afastamento da vida social ou perda temporária de bens ou da própria vida."
    },
    86: {
        "titulo": "Arcano 86",
        "descricao": "Significa vitória sobre alguma coisa conseguida após muita luta e determinação."
    },
    87: {
        "titulo": "Arcano 87",
        "descricao": "Reportar-se ao"
    },
    88: {
        "titulo": "Arcano 88",
        "descricao": "Reportar-se ao"
    },
    89: {
        "titulo": "Arcano 89",
        "descricao": "Significa mérito não reconhecido."
    },
    90: {
        "titulo": "Arcano 90",
        "descricao": "Reportar-se ao"
    },
    91: {
        "titulo": "Arcano 91",
        "descricao": "Período de solidão enquanto perdurar a influência do Arcano."
    },
    92: {
        "titulo": "Arcano 92",
        "descricao": "União tardia ou uma associação com grupos ou pessoas."
    },
    93: {
        "titulo": "Arcano 93",
        "descricao": "Significa um grande período de sabedoria e bons resultados."
    },
    94: {
        "titulo": "Arcano 94",
        "descricao": "Significa solidão na velhice ou morte de pessoa idosa."
    },
    95: {
        "titulo": "Arcano 95",
        "descricao": "Significa reconhecimento intelectual."
    },
    96: {
        "titulo": "Arcano 96",
        "descricao": "Significa amores secretos e que poderão causar graves problemas."
    },
    97: {
        "titulo": "Arcano 97",
        "descricao": "Significa decisão difícil ou solidão a muito esperada que se concretiza."
    },
    98: {
        "titulo": "Arcano 98",
        "descricao": "Significa alto cargo e grande influência."
    },
    99: {
        "titulo": "Arcano 99",
        "descricao": "Significa muito dinheiro e riqueza material"
    }
}

def get_descricao_arcano(numero):
    """Retorna os dados do arcano ou um padrão se não existir."""
    if numero in arcanos:
        return arcanos[numero]
    
    # Retorno padrão para não quebrar a tela se o número não estiver cadastrado
    return {
        "image": "", 
        "titulo": f"Arcano {numero}", 
        "descricao": "Descrição não encontrada para este arcano."
    }