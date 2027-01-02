---
title: "Biblio::Thesaurus::ModRewrite(3)"
name: "biblio-thesaurus-modrewrite"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-thesaurus-modrewrite/"
description: "Biblio::Thesaurus::ModRewrite – a module to manipulate ontologies"
---

<p>Biblio::Thesaurus::ModRewrite – a module to manipulate ontologies</p> <h2>VERSION</h2>
<p>Version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code>  use Biblio::Thesaurus;
  use Biblio::Thesaurus::ModRewrite;
  my $code = "Lisbon 'city-of' Portugal =&gt; add (Lisbon 'city-of' Europe).";
  $thesaurus = thesaurusLoad($file);
  $obj = Biblio::Thesaurus::ModRewrite-&gt;new($thesaurus);
  $obj-&gt;process($code);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a compiler to run programs written in a domain specific language that can be used to manipulate information in ontologies. This domain specific language is called OML and is described in the next section.</p> <h2>OML</h2>
<p>OML is a domain specific language that can be used to describe operations that manipulate information in a ontology. Programs written in OML are a set of rules that are executed in order, each rule looks something like:</p>

<pre>  pattern =&gt; action .
</pre>
<p>Which means that when the &quot;pattern&quot; is found the given &quot;action&quot; block is executed.</p> <h3>Patterns</h3>
<p>Patterns describe information in the ontology. A pattern can be used to represent terms, relations, relations between terms, or any combination of any of these.</p> <h3>Actions</h3>
<p>The action block is used to describe the operations that are going to be executed if a given pattern is found.</p> <h2>FUNCTIONS</h2> <h3>new</h3>
<p>This function creates a new object and stores the source file for the thesaurus given as argument.</p> <h3>process</h3>
<p>This function processes source code written in OML. This and &quot;new&quot; should be the only functions you need to call to use this module.</p> <h3>parseFile</h3>
<p>This function parses the source code and builds a parsing tree. The parser is defined in the Biblio::Thesaurus::ModRewrite::Parser module.</p> <h3>buildSemanticTree</h3>
<p>This function calculates the solution node for every pattern in the parsing tree.</p> <h3>calc_set</h3>
<p>This function calculates the solution for a given pattern.</p> <h3>_intersect</h3>
<p>This function is used by &quot;calc_set&quot; and should not be called on it's own.</p> <h3>_comum</h3>
<p>This function is used by &quot;calc_set&quot; and should not be called on it's own.</p> <h3>_union</h3>
<p>This function is used by &quot;calc_set&quot; and should not be called on it's own.</p> <h3>run_program</h3>
<p>This function executes every action for each rule in an OML program.</p> <h3>execute</h3>
<p>This function is used to execute an action.</p> <h2>EXAMPLES</h2>
<p>Look in the <i>examples</i> and <i>bin</i> directory for sample programs.</p> <h2>AUTHOR</h2>
<p>Nuno Carvalho, &quot;&lt;smash@cpan.org&gt;&quot;</p>
<p>J.Joao Almeida, &quot;&lt;jj@di.uminho.pt&gt;&quot;</p>
<p>Alberto Simoes, &quot;&lt;albie@alfarrabio.di.uminho.pt&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Nuno Carvalho, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
