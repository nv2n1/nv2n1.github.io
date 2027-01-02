---
title: "Pegex::Compiler(3)"
name: "pegex-compiler"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pegex-compiler/"
description: "Pegex::Compiler – Pegex Compiler"
---

<p>Pegex::Compiler – Pegex Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pegex::Compiler;
    my $grammar_text = '... grammar text ...';
    my $pegex_compiler = Pegex::Compiler-&gt;new();
    my $grammar_tree = $pegex_compiler-&gt;compile($grammar_text)-&gt;tree;</code></pre><p>or:</p><pre><code>    perl -Ilib -MYourGrammarModule=compile</code></pre><h2>DESCRIPTION</h2>
<p>The Pegex::Compiler transforms a Pegex grammar string (or file) into a compiled form. The compiled form is known as a grammar tree, which is simply a nested data structure.</p>
<p>The grammar tree can be serialized to YAML, JSON, Perl, or any other programming language. This makes it extremely portable. Pegex::Grammar has methods for serializing to all these forms.</p>
<p>NOTE: Unless you are developing Pegex based modules, you can safely ignore <br/> this module. Even if you are you probably won't use it directly. See [In <br/> Place Compilation] below.</p> <h2>METHODS</h2>
<p>The following public methods are available:</p>
<dl> 
<dt>&quot;$compiler = Pegex::Compiler-&gt;new();&quot;</dt> 
<dd>Return a new Pegex::Compiler object.</dd> 
<dt>&quot;$grammar_tree = $compiler-&gt;compile($grammar_input);&quot;</dt> 
<dd>Compile a grammar text into a grammar tree that can be used by a Pegex::Parser. This method is calls the &quot;parse&quot; and &quot;combinate&quot; methods and returns the resulting tree. <p>Input can be a string, a string ref, a file path, a file handle, or a Pegex::Input object. Return $self so you can chain it to other methods.</p> </dd> 
<dt>&quot;$compiler-&gt;parse($grammar_text)&quot;</dt> 
<dd>The first step of a &quot;compile&quot; is &quot;parse&quot;. This applies the Pegex language grammar to your grammar text and produces an unoptimized tree. <p>This method returns $self so you can chain it to other methods.</p> </dd> 
<dt>&quot;$compiler-&gt;combinate()&quot;</dt> 
<dd>Before a Pegex grammar tree can be used to parse things, it needs to be combinated. This process turns the regex tokens into real regexes. It also combines some rules together and eliminates rules that are not needed or have been combinated. The result is a Pegex grammar tree that can be used by a Pegex::Parser. <p>NOTE: While the parse phase of a compile is always the same for various <br/> programming languages, the combinate phase takes into consideration and <br/> special needs of the target language. Pegex::Compiler only combinates <br/> for Perl, although this is often sufficient in similar languages like <br/> Ruby or Python (PCRE based regexes). Languages like Java probably need <br/> to use their own combinators.</p> </dd> 
<dt>&quot;$compiler-&gt;tree()&quot;</dt> 
<dd>Return the current state of the grammar tree (as a hash ref).</dd> 
<dt>&quot;$compiler-&gt;to_yaml()&quot;</dt> 
<dd>Serialize the current grammar tree to YAML.</dd> 
<dt>&quot;$compiler-&gt;to_json()&quot;</dt> 
<dd>Serialize the current grammar tree to JSON.</dd> 
<dt>&quot;$compiler-&gt;to_perl()&quot;</dt> 
<dd>Serialize the current grammar tree to Perl.</dd>
</dl> <h2>IN PLACE COMPILATION</h2>
<p>When you write a Pegex based module you will want to precompile your grammar into Perl so that it has no load penalty. Pegex::Grammar provides a special mechanism for this. Say you have a class like this:</p>

<pre>    package MyThing::Grammar;
    use Pegex::Base;
    extends 'Pegex::Grammar';
    use constant file =&gt; '../mything-grammar-repo/mything.pgx';
    sub make_tree {
    }
</pre>
<p>Simply use this command:</p>

<pre>    perl -Ilib -MMyThing::Grammar=compile
</pre>
<p>and Pegex::Grammar will call Pegex::Compile to put your compiled grammar inside your &quot;make_tree&quot; subroutine. It will actually write the text into your module. This makes it trivial to update your grammar module after making changes to the grammar file.</p>
<p>See Pegex::JSON for an example.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2020. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
