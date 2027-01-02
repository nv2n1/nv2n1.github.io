---
title: "POD2::PT::POD2::Base(3)"
name: "pod2-pt-pod2-base"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod2-pt-pod2-base/"
description: "POD2::PT::POD2::Base"
---

<h2>NOME</h2>
<p>POD2::Base~[pt] - Módulo básico para traduções de documentação Perl</p> <h2>SINOPSE</h2>
<pre>    use POD2::Base;
    $pod2 = POD2::Base-&gt;new({ lang =&gt; 'EO' });
    @dirs = $pod2-&gt;pod_dirs;
    $re = $pod2-&gt;search_perlfunc_re;
</pre> <h2>DESCRIÇÃO</h2>
<p>Este código é uma abstração do código em POD2::IT e POD2::FR, módulos que pertencem aos projetos italiano e francês de tradução dos documentos que acompanham o interpretador Perl.</p>
<p>Com o pacote de tradução já instalado, a documentação traduzida pode ser acessada através do comando:</p>

<pre>    $ perldoc POD2::&lt;lang&gt;::&lt;podname&gt;
</pre>
<p>(onde &lt;lang&gt; é uma abreviação para linguagem como IT, FR, TLH, etc.)</p>
<p>Isto funciona seguramente até para as versões antigas do perldoc. Não é muito conveniente mas sempre funciona.</p>
<p>Para incrementar o suporte para leitura destes documentos traduzidos, o programa perldoc (desde a versão 3.14_01) foi atualizado para encontrar PODs traduzidos assim:</p>

<pre>    $ perldoc -L IT &lt;podpage&gt;
    $ perldoc -L FR -f &lt;function&gt;
    $ perldoc -L TLH -q &lt;FAQregex&gt;
</pre>
<p>(Nota: Este suporte foi distribuído junto da versão 5.10.0 do interpretador Perl recentemente disponilizado no CPAN.)</p>
<p>O objetivo desta classe é prover uma base mínima para ajudar o &quot;perldoc&quot; e os autores de projetos de tradução a fazerem seu trabalho.</p> <h2>SUBCLASSES</h2>
<p>Se você quer escrever um pacote de tradução (e tem algumas necessidades de personalização), seu trabalho pode ser diminuído se você criar uma subclasse de &quot;POD2::Base&quot;.</p>
<p>Por exemplo, um exemplo mínimo é ilustrado abaixo.</p>

<pre>    package POD2::TLH; # Klingon
    use POD2::Base;
    our @ISA = qw( POD2::Base );
    sub search_perlfunc_re { # ajuda 'perldoc -f' a funcionar
        return 'Klingon Listing of Perl Functions';
    }
    1;
</pre>
<p>E então</p>

<pre>    $ perldoc -L tlh perlintro
</pre>
<p>vai lhe apresentar a introdução de Perl na linguagem Klingon (desde que um arquivo <i>POD2/TLH/perlintro.pod</i> tenha sido distribuído junto com <i>POD2/TLH.pm</i>) e</p>

<pre>    $ perldoc -L tlh -f pack
</pre>
<p>vai encontrar a documentação em Klingon de &quot;pack&quot; (se <i>POD2/TLH/perlfunc.pod</i> foi disponibilizado também).</p> <h2>MÉTODOS</h2>
<p>Este módulo foi projetado como uma classe OO com uma API bem pequena.</p>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>    $pod2 = POD2::Base-&gt;new(\%args);
    $pod2 = POD2::ANY-&gt;new();
    </pre> <p>O constructor. A criação de uma instância pode se fazer de modo similar a:</p>  <pre>    $pod2 = POD2::Base-&gt;new({ lang =&gt; 'tlh' });
    </pre> <p>onde as opções suportadas são:</p> </dd>
</dl> <ul> <li>&quot;lang&quot; <p>Especifica o código da linguagem em que estamos interessados. Este parâmetro é obrigatório, mas pode ser extraído do nome da subclasse, como explicado mais abaixo.</p> </li> <li>&quot;inc&quot; <p>Este parâmetro é usado para substituir a lista de diretórios para as bibliotecas Perl onde procuram-se os documentos POD (ou seja, @INC). Na maior parte do tempo, você não vai querer mexer com isto. Este parâmetro é mais útil para <i>debugging</i> e testes.</p> <p>Espera-se um <i>array ref</i>.</p> </li>
</ul> <p>Se &quot;POD2::ANY&quot; é uma subclasse de &quot;POD2::Base&quot;, o construtor herdado funcionará sem argumentos extraindo 'ANY' do nome do pacote e usando-o como o código da linguagem desejada.</p>
<p>Note que o uso de &quot;inc&quot; no construtor congela a lista de diretórios vasculhados pela instância &quot;POD2::Base&quot;. Se não é usado, o conteúdo atualizado de @INC é usado em cada chamada de &quot;pod_dirs&quot; (de tal forma que mudanças dinâmicas no <i>path</i> para as bibliotecas Perl são percebidas). É isto que queríamos dizer com &quot;Na maior parte do tempo, você não vai querer mexer com isto.&quot;</p> <dl> 
<dt><b>pod_dirs</b></dt> 
<dd> <pre>    @dirs = $pod2-&gt;pod_dirs;
    @dirs = $pod2-&gt;pod_dirs(\%options);
    </pre> <p>Usado por &quot;Pod::Perldoc&quot; para descobrir onde procurar por PODs traduzidos.</p> <p>O comportamento padrão de &quot;POD2::Base&quot; é encontrar cada diretório <i>POD2/&lt;lang&gt;/</i> sob os diretórios de bibliotecas Perl (@INC) ou na lista dada como o argumento &quot;inc&quot; no construtor.</p> <p>As opções suportadas são:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;test&quot; <p>Por <i>default</i>, o retorno de &quot;pod_dirs&quot; não inclui diretórios POD que não existem (testados com &quot;-d&quot;). Se um valor falso explícito é dado para esta opção (por exemplo, &quot;test =&gt; 0&quot;), este teste não é feito e &quot;pod_dirs&quot; inclui todos candidatos <i>POD2/&lt;lang&gt;/</i> abaixo dos diretórios de bibliotecas. (Útil para o <i>debugging</i> deste módulo, mas sem outros usos práticos além deste.)</p> </dd>
</dl> 
<dl> 
<dt><b>search_perlfunc_re</b></dt> 
<dd> <pre>    $re = $pod2-&gt;search_perlfunc_re;
    </pre> <p>Para implementar &quot;perldoc -f &lt;function&gt;&quot; o código atual de &quot;Pod::Perldoc&quot; usa um <i>string</i> fixo &quot;Alphabetical Listing of Perl Functions&quot; ou o retorno deste método (em uma regex) para pular a introdução e alcançar a listagem das funções <i>builtin</i>. Então um pacote de tradução com a correspondente tradução de <i>perlfunc.pod</i> deve definir este método para fazer &quot;perldoc -L &lt;lang&gt; -f &lt;function&gt;&quot; funcionar corretamente.</p> </dd>
</dl>
<p>Há outros métodos documentados abaixo. Entretanto, eles provavelmente serão tornados obsoletos em versões futuras quando forem projetados e implementados métodos mais gerais de encontrar e mostrar os metadados sobre os PODs traduzidos.</p>
<dl> 
<dt><b>pod_info</b></dt> 
<dd> <pre>    $hashref = $pod2-&gt;pod_info;
    </pre> <p>Usado pelo próprio &quot;POD2::Base&quot; e seus ancestrais &quot;POD2::IT&quot; e &quot;POD2::FR&quot;. O retorno contém alguns metadados sobre os PODs traduzidos usados pelos métodos &quot;print_pod&quot; e &quot;print_pods&quot;.</p> <p>Ao fazer subclasses seguindo o padrão de &quot;POD2::IT&quot; e &quot;POD2::FR&quot;, você <b>deve</b> redefinir este método com a informação atual sobre quais traduções POD o pacote atual está disponibilizando.</p> </dd> 
<dt><b>print_pods</b></dt> 
<dd> <pre>    $pod2-&gt;print_pods;
    </pre> <p>Mostra (via &quot;print&quot;) todos PODs traduzidos e a versão correspondente de Perl dos arquivos originais.</p> </dd> 
<dt><b>print_pod</b></dt> 
<dd> <pre>    $pod2-&gt;print_pod(@pages);
    $pod2-&gt;print_pod(); # usa @ARGV
    </pre> <p>Mostra a versão de Perl correspondente dos arquivos originais associados aos PODs passados como argumentos.</p> </dd>
</dl> <h2>EXEMPLOS</h2> <h3>POD2::TLH</h3>
<p>Uma versão mais completa de &quot;POD2::TLH&quot; pode-se parecer com isto:</p>

<pre>    package POD2::TLH; # Klingon
    use POD2::Base;
    our @ISA = qw( POD2::Base );
    sub search_perlfunc_re {
        return 'Klingon Listing of Perl Functions';
    }
    sub pod_info {
        return { perlintro =&gt; '5.8.8' };
    }
    1;
</pre>
<p>E você pode experimentar:</p>

<pre>    use POD2::TLH;
    my $pod2 = 'POD2::TLH';
    $pod2-&gt;print_pods();
    $pod2-&gt;print_pod('pod_foo', 'pod_baz', ...);
</pre> <h3>OS ARQUIVOS INSTALADOS</h3>
<p>Se você quer descobrir quais arquivos PODs de uma dada linguagem que estão instalados junto com seu interpretador Perl, você pode usar um código similar a este.</p>

<pre>    use File::Find;
    use POD2::Base;
    my $pod2 = POD2::Base-&gt;new({ lang =&gt; $lang });
    my @files;
    find sub { push @files, $File::Find::name } if -f },
         $pod2-&gt;pod_dirs;
    print &quot;$_\n&quot; for @files;
</pre>
<p>Na distribuição &quot;POD2-Base&quot;, é incluído um script <i>eg/list.pl</i> com uma versão estendida deste código.</p>
<p>As regras para encontrar POD em arquivos <i>.pod</i>, <i>.pm</i> e outros pertencem ao módulo Pod::Perldoc. Assim &quot;POD2::Base&quot; não tenta repetir esta funcionalidade aqui.</p> <h2>AUTORES</h2>
<p>Enrico Sorcinelli &lt;bepi at perl.it&gt; (pelo código original em POD2::IT)</p>
<p>Adriano Ferreira &lt;ferreira at cpan.org&gt;</p> <h2>VEJA TAMBÉM</h2>
<p>POD2::IT, POD2::FR, POD2::LT, POD2::CN, perldoc, perl.</p>
<p>A versão original deste documento: POD2::Base.</p>
<p>(O propósito desta tradução é servir como um primeiro teste para experimentar o suporte dos vários modules Pod e <i>sites</i> Perl aos PODs traduzidos.)</p>
<p>(This translation was supplied as a front test against the support of the many Pod modules and Perl sites on translated PODs.)</p> <h2>COPYRIGHT E LICENÇA</h2>
<p>Copyright (C) 2004-2006 Perl.it / Perl Mongers Italia</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
