---
title: "Module::Install::Copyright(3)"
name: "module-install-copyright"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-copyright/"
description: "Module::Install::Copyright – package a COPYRIGHT file with a distribution"
---

<p>Module::Install::Copyright – package a COPYRIGHT file with a distribution</p> <h2>SYNOPSIS</h2>
<p>In Makefile.PL:</p><pre><code>        write_copyright_file;</code></pre><h2>DESCRIPTION</h2>
<p>Extracts copyright and licensing information from embedded pod and/or RDF metadata included in the distribution, and outputs it as a text file called &quot;COPYRIGHT&quot; which should roughly conform to the Debian copyright file format.</p>
<p>This module provides one function for use in Module::Install-based Makefile.PL scripts:</p>
<dl> 
<dt>&quot;write_copyright_file&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Module-Install-Copyright&gt;.</p> <h2>SEE ALSO</h2>
<p>This is a plugin for Module::Install.</p>
<p>It relies on metadata from Module::Install::RDF.</p>
<p>It outputs data roughly conforming to &lt;http://www.debian.org/doc/packaging-manuals/copyright-format/1.0/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2013 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
