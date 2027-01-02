---
title: "App::mkdist(3)"
name: "app-mkdist"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-mkdist/"
description: "App::mkdist – create distributions that will use Module::Package::RDF."
---

<p>App::mkdist – create distributions that will use Module::Package::RDF.</p> <h2>SYNOPSIS</h2>
<pre><code>  mkdist Local::Example::Useful</code></pre><h2>DESCRIPTION</h2>
<p>This package provides just one (class) method:</p>
<dl> 
<dt>&quot;App::mkdist-&gt;create($distname, %options)&quot;</dt> 
<dd>Create a distribution directory including all needed files.</dd>
</dl>
<p>There are various methods that may be useful for people subclassing this class to look at (and possibly override).</p>
<dl> 
<dt>&quot;set_defaults&quot;</dt> 
 
<dt>&quot;create_module&quot;</dt> 
 
<dt>&quot;create_makefile_pl&quot;</dt> 
 
<dt>&quot;create_metadata&quot;</dt> 
 
<dt>&quot;create_tests&quot;</dt> 
 
<dt>&quot;create_author_tests&quot;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Module::Package::RDF.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2011-2013 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
