---
title: "PDF::FDF::Simple::Builder(3)"
name: "pdf-fdf-simple-builder"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fdf-simple-builder/"
description: "PDF::FDF::Simple::Builder – Module::Build extensions for PDF::FDF::Simple"
---

<p>PDF::FDF::Simple::Builder – Module::Build extensions for PDF::FDF::Simple</p> <h2>SYNOPSIS</h2>
<pre><code> perl Build.PL
 ./Build grammar
 ./Build
 ./Build test
 ./Build install</code></pre><h2>DESCRIPTION</h2>
<p>Provides Module::Build extensions, mainly for precompiling the grammar file.</p> <h2>FUNCTIONS</h2> <h3>ACTION_grammar</h3>
<p>This defines an Build action &quot;grammar&quot; which precompiles the grammar using Parse::RecDescent and moves the file to lib/PDF/FDF/Simple/Grammar.pm. It is usually done by the maintainer, before he builds a dist file for CPAN.</p> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>Steffen Schwigon &lt;ss5@renormalist.net&gt;,</dd>
</dl>
