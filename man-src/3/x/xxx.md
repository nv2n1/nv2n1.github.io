---
title: "XXX(3)"
name: "xxx"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xxx/"
description: "XXX – See Your Data in the Nude"
---

<p>XXX – See Your Data in the Nude</p> <h2>VERSION</h2>
<p>This document describes XXX version <b>0.38</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>    use XXX;
    XXX my $dog = Dog-&gt;new({has =&gt; ['fleas', 'style']});
    my $dog = XXX Dog-&gt;new({has =&gt; ['fleas', 'style']});
    my $dog = Dog-&gt;new(XXX {has =&gt; ['fleas', 'style']});
    my $dog = Dog-&gt;new({XXX has =&gt; ['fleas', 'style']});
    my $dog = Dog-&gt;new({has =&gt; XXX ['fleas', 'style']});
    my $dog = Dog-&gt;new({has =&gt; [XXX 'fleas', 'style']});</code></pre><h2>DESCRIPTION</h2>
<p>&quot;XXX.pm&quot; exports a function called &quot;XXX&quot; that you can put just about <br/> anywhere in your Perl code to make it die with a YAML dump of the <br/> arguments to its right.</p>
<p>The charm of XXX-debugging is that it is easy to type, rarely requires parens and stands out visually so that you remember to remove it.</p>
<p>&quot;XXX.pm&quot; also exports &quot;WWW&quot;, &quot;YYY&quot; and &quot;ZZZ&quot; which do similar <br/> debugging things.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;WWW&quot;</dt> 
<dd>&quot;WWW&quot; will warn a dump of its arguments, and then return the original arguments. This means you can stick it in the middle of expressions. <p>NOTE: If you use WWW with Test::More, it will &quot;diag()&quot; rather than &quot;warn()&quot;.</p> <p>mnemonic: W for warn</p> </dd> 
<dt>&quot;XXX&quot;</dt> 
<dd>&quot;XXX&quot; will die with a dump of its arguments. <p>mnemonic: XXX == Death, Nudity</p> </dd> 
<dt>&quot;YYY&quot;</dt> 
<dd>&quot;YYY&quot; will print a dump of its arguments, and then return the original arguments. This means you can stick it in the middle of expressions. <p>NOTE: If you use YYY with Test::More, it will &quot;note()&quot; rather than <br/> &quot;print()&quot;.</p> <p>mnemonic: YYY == Why Why Why??? or YAML YAML YAML</p> </dd> 
<dt>&quot;ZZZ&quot;</dt> 
<dd>&quot;ZZZ&quot; will Carp::confess a dump of its arguments. <p>mnemonic: You should confess all your sins before you sleep. zzzzzzzz</p> </dd> 
<dt>&quot;DDD&quot;</dt> 
<dd>&quot;DDD&quot; will start an interactive debugger session using the &quot;Enbugger&quot; module. By default it will use the Perl debugger, but you can switch to the fancier Devel::Trepan debugger by setting the enviroment variable &quot;PERL_XXX_DEBUGGER=trepan&quot;. <p>In the debugger session you will be able to both read and modify all variables including lexical variables.</p> <p>mnemonic: Debug, Debug, Debug!</p> </dd>
</dl> <h2>USE XXX WITHOUT &quot;USE XXX;&quot;</h2>
<p>If you &quot;export PERL5OPT='-MXXX=global'&quot; in your shell environment, then &quot;XXX&quot; will be always be loaded, and all the functions will also be exported into the &quot;main&quot; namespace. That means you can call &quot;XXX&quot; from any package with &quot;::XXX&quot; (since &quot;::&quot; is a synonym for &quot;main::&quot;).</p>
<p>Also &quot;XXX&quot; will be exported as $::XXX which you can use like this:</p>

<pre>    $self-&gt;foo-&gt;$::WWW-&gt;bar;
</pre>
<p>This will warn a YAML dump of $self, returning $self so that &quot;bar&quot; will be called correctly.</p> <h2>CONFIGURATION</h2>
<p>By default, &quot;XXX&quot; uses YAML::PP to dump your data. You can change this like so:</p>

<pre>    use XXX -with =&gt; 'Data::Dumper';
    use XXX -with =&gt; 'Data::Dump';
    use XXX -with =&gt; 'Data::Dump::Color';
    use XXX -with =&gt; 'YAML';
    use XXX -with =&gt; 'YAML::XS';
    use XXX -with =&gt; 'YAML::SomeOtherYamlModule';
    use XXX -with =&gt; 'JSON::Color';
    use XXX -with =&gt; 'JSON::SomeOtherJsonModule';
</pre>
<p>You can also use the environment variable &quot;PERL_XXX_DUMPER&quot; to set the module, for example;</p>

<pre>    PERL_XXX_DUMPER=JSON::Color perl script.pl
    PERL_XXX_DUMPER=YAML::PP::Highlight perl script.pl
</pre>
<p>Only modules with names beginning with 'YAML' or 'JSON', and the Data::Dumper, Data::Dump, and Data::Dump::Color modules are supported.</p>
<p>If you need to load XXX with &quot;require&quot;, you can set the dumper module with the $XXX::DumpModule global variable.</p>

<pre>    require XXX;
    $XXX::DumpModule = 'YAML::Syck';
    XXX::XXX($variable);
</pre> <h2>STACK TRACE LEVEL</h2>
<p>If you call a debugging function that calls &quot;XXX&quot; for you, &quot;XXX&quot; will print the wrong file and line number. To force &quot;XXX&quot; to skip a package in the call stack, just define the &quot;XXX_skip&quot; constant like this:</p>

<pre>    package MyDebugger;
    use constant XXX_skip =&gt; 1;
    sub debug {
        require XXX;
        XXX::XXX(@_);
    }
</pre>
<p>Now calls to MyDebugger::debug will print the file name you called it from, not from MyDebugger itself.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2006-2021. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
