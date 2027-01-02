---
title: "Biblio::Thesaurus::ModRewrite::Embed(3)"
name: "biblio-thesaurus-modrewrite-embed"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-thesaurus-modrewrite-embed/"
description: "Biblio::Thesaurus::ModRewrite::Embed – a module to embed OML programs in Perl code."
---

<p>Biblio::Thesaurus::ModRewrite::Embed – a module to embed OML programs in Perl code.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Biblio::Thesaurus::ModRewrite::Embed;
  OML proc
  $city 'city-of' $country =&gt; sub { print "$city is in $country\n"; }.
  ENDOML
  proc('ontology.iso');</code></pre><h2>DESCRIPTION</h2>
<p>This module can be used to embed OML programs in Perl source code. This module works as a filter for the source code, so you should only need to load it.</p> <h2>FUNCTIONS</h2> <h3>buildOML</h3>
<p>This function is used to create a new function to execute the OML code found.</p> <h3>FILTER</h3>
<p>This filters your Perl source code.</p> <h2>EXAMPLES</h2>
<p>Look in the <i>examples</i> and <i>bin</i> directory for sample programs.</p> <h2>AUTHOR</h2>
<p>Nuno Carvalho, &quot;&lt;smash@cpan.org&gt;&quot;</p>
<p>J.Joao Almeida, &quot;&lt;jj@di.uminho.pt&gt;&quot;</p>
<p>Alberto Simoes, &quot;&lt;albie@alfarrabio.di.uminho.pt&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Nuno Carvalho, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
