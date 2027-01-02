---
title: "Module::Install::RDF(3)"
name: "module-install-rdf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-rdf/"
description: "Module::Install::RDF – advanced metadata for your distribution"
---

<p>Module::Install::RDF – advanced metadata for your distribution</p> <h2>SYNOPSIS</h2>
<p>In Makefile.PL:</p><pre><code>  rdf_metadata;     # reads "meta/*"
  write_meta_ttl;   # writes "META.ttl"</code></pre><h2>DESCRIPTION</h2>
<p>This module doesn't really do much on its own, but is a pre-requisite for Module::Install::DOAP.</p>
<p>Specifically, it reads all the RDF it can find in the distribution's &quot;meta&quot; directory and exposes it for other modules to make use of. It also allows you to write out a combined graph using Turtle.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>Module::Install, Module::Install::DOAP, Module::Install::DOAPChangeSets .</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2011-2013 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
