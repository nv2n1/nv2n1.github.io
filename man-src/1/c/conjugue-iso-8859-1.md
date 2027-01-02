---
title: "conjugue-ISO-8859-1(1)"
name: "conjugue-iso-8859-1"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conjugue-iso-8859-1/"
description: "conjugue-ISO-8859-1"
---

<h2>NOME</h2>
<p>conjugue - conjugador de verbos da língua portuguesa</p> <h2>SINOPSE</h2>
<p><b>conjugue [-v VARIÁVEL=valor] ...</b></p> <h2>DESCRIÇÃO</h2>
<p><b>conjugue</b> lê um banco de verbos contendo paradigmas e listas de verbos que se conjugam segundo cada paradigma, e permite conjugar verbos através de um interface iterativa ou na forma de um comando simples dado no prompt do shell.</p>
<p>Pode‐se passar parâmetros para o <b>conjugue</b> através da opção <b>-v</b> do <b>awk,</b> que permite predefinir o valor de uma variável. As variáveis no caso são:</p>

<dl> 
<dt><b>BANCO</b></dt> 
<dd>Path completo do banco de verbos (default /usr/lib/brazilian-conjugate/verbos).  </dd> 
<dt><b>NOVOS</b></dt> 
<dd>Path completo do arquivo onde o <b>conjugue</b> apenda verbos novos, que não constam ainda do banco (default $HOME/.conjugue-novos).  </dd> 
<dt><b>FORMATO</b></dt> 
<dd>Formato da saída. A saída é a conjugação (as formas) do(s) verbos que se deseja conjugar. As possibilidades para a saída são: <b>c</b> (curto, usado para gerar listas de palavras), <b>n</b> (normal, o formato original, um pouco críptico), <b>ci</b> (usado para listar os verbos para o br.ispell), <b>aa</b> (usado para gerar as regras de afixos verbais do br.ispell), <b>l</b> (longo, um pouco menos críptico do que o &quot;n&quot;) e <b>ll</b> (muito longo, semelhante ao que as gramáticas costumam usar). <b>b</b> (usado para gerar a lista dos paradigmas ou dos verbos nos formatos do dicionário base). O formato default é <b>l.</b>  </dd> 
<dt><b>CMD</b></dt> 
<dd>Execute esse comando. Nesse caso, o <b>conjugue</b> executa o comando dado e abandona. De outra forma, o <b>conjugue</b> apresentará um prompt para a entrada de comandos iterativos. Os comandos disponíveis são <b>?</b> para mostrar um sumário dos comandos, <b>a</b> para listar as abreviações, <b>n</b> para exibir algumas notas, <b>f</b> para abandonar, e <b>T</b> para conjugar todos os verbos do banco. Para conjugar um verbo determinado, basta entrar com esse verbo no prompt de comandos (ou indicá‐lo na linha de comandos como valor inicial de <b>CMD</b> ).  </dd>
</dl> <h2>EXEMPLOS</h2>
<p>1. Conjugar o verbo &quot;amar&quot; com a saída no formato muito longo:</p>
<p>$ conjugue -v FORMATO=ll -v CMD=amar</p>
<p>2. Entrar no modo iterativo e exibe as conjugações no formato muito longo:</p>
<p>$ conjugue -v FORMATO=ll</p>
<p>3. Conjugar todos os verbos do banco explicitado, gerando uma lista de radicais para o br.ispell:</p>
<p>$ conjugue -v BANCO=verbos -v FORMATO=ci -v CMD=T</p>
 <h2>BANCO DE VERBOS</h2>
<p>O Banco de verbos contém a conjugação dos paradigmas e, para cada um deles, uma lista de verbos que se conjugam segundo aquele paradigma. Cada paradigma pode conter também informações para a heurística que deduz o paradigma a ser utilizado nos casos em que o banco não contém essa informação. Segue uma descrição do formato do banco de verbos:</p>
<p>S == [a-záéíóúàèìòùçãõü]+ <br/> V == Sr <br/> L == [S(,S)*] <br/> F == L(:L)* <br/> T == FN|IP|PI|II|EI|MI|TI|FI|PS|IS|FS|IA|IN <br/> P == paradigma:V[:S]&lt;lf&gt;(T:F&lt;lf&gt;)*&lt;lf&gt; <br/> A == abundante:V:L&lt;lf&gt; <br/> B == [[P(V0*]|[A]]*</p>
<p>O banco pode conter, em qualquer posição, linhas começadas com o caracter &quot;#&quot; ou linhas em branco, que são desprezadas.</p>
<p>Em termos semânticos, os símbolos da gramática representam:</p>
<p>S String não nula <br/> V Verbo <br/> L Lista de strings <br/> F Flexão num tempo ou modo <br/> T Nome de tempo ou modo <br/> P Paradigma <br/> A Particípio abundante <br/> B Banco</p>
<p>O termo &lt;lf&gt; é uma quebra de linha. A lista de verbos que segue um dado paradigma são os verbos que se conjugam conforme aquele paradigma. A string eventualmente dada como último componente na linha P é a terminação que heuristicamente será utilizada para decidir quando usar aquele paradigma (no caso de verbos que não especificam um paradigma).</p>
 <h2>REGRAS DE TRANSFORMAÇÃO DE RADICAIS</h2>
<p>Alguns verbos irregulares têm o radical alterado ao longo da conjugação. Por esse motivo, é necessário que o programa deduza a partir do paradigma uma regra de alteração do radical, que será aplicada em todos os verbos que seguem aquele paradigma. Por exemplo, no verbo &quot;seguir&quot; a vogal &quot;e&quot; do radical é trocada por &quot;i&quot; em alguns casos (&quot;eu sigo&quot;).</p>
<p>O modo com que isso vem sendo tratado é meramente conhecer de antemão os tipos de alterações de radicais, e codificá‐las. Até o momento foi possível codificar todas as regras de modificação de radicais através de variações de uma única regra, a saber, a substituição da última vogal do radical ou da última vogal do radical após o descarte da sua última letra.</p>
<p>O função <b>normaliza</b> do script contém uma tabela de transformação de vogais que cobre todas as transformações conhecidas até o momento. Na eventualidade do conjugue exibir a mensagem &quot;vogal não normalizada&quot; ao ser iniciado, será necessário incluir uma nova regra de substituição de vogais na função <b>normaliza,</b> e a sua inversa na função <b>desnormaliza.</b> O script documenta como adicionar novas regras.</p>
 <h2>FORMAS ENCLÍTICAS</h2>
<p>A ênclise em alguns casos provoca alteração ortográfica do verbo, como por exemplo &quot;amá‐la&quot; (amar+ela). A partir da versão 1.1 o conjugue possui suporte específico para gerar algumas dessas formas, mas isso só está ativo quando o formato de saída é &quot;ci&quot;. Para maiores detalhes, cheque por favor o fonte do conjugue.</p>
 <h2>ARQUIVOS</h2>
<p>/usr/lib/brazilian-conjugate/verbos - banco de verbos.</p>
<p>$HOME/.conjugue-novos - arquivo para apendar verbos que não constam do banco.</p>
 <h2>BUGS</h2>
<p>O arquivo no qual vão sendo apendados verbos novos não é lido pelo conjugue na inicialização.</p>
<p>A ocorrência de um mesmo verbo mais de uma vez no banco provoca malfuncionamento do programa.</p>
<p>Essa man page contém caracteres acentuados, que em alguns sistemas talvez não sejam exibidos. Para visualizá‐la corretamente, utilize um fonte ISO e, se o <b>groff</b> estiver disponível, tente o comando</p>
<p>$ groff -Tlatin1 -man conjugue.1|more</p>
 <h2>VER TAMBÉM</h2>
<p><b>ispell</b>(1),</p> <h2>AUTOR</h2>
<p>Ricardo Ueda Karpischek &lt;ueda@ime.usp.br&gt;</p>
