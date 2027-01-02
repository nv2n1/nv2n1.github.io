---
title: "Module::Install::Credits(3)"
name: "module-install-credits"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-credits/"
description: "Module::Install::Credits – package a CREDITS file with a distribution"
---

<p>Module::Install::Credits – package a CREDITS file with a distribution</p> <h2>SYNOPSIS</h2>
<p>In Makefile.PL:</p><pre><code>        write_credits_file;</code></pre><h2>DESCRIPTION</h2>
<p>Extracts copyright and licensing information from RDF metadata included in the distribution, and outputs it as a text file called &quot;CREDITS&quot;.</p>
<p>This module provides one function for use in Module::Install-based Makefile.PL scripts:</p>
<dl> 
<dt>&quot;write_credits_file&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Module-Install-Copyright&gt;.</p> <h2>SEE ALSO</h2>
<p>This is a plugin for Module::Install.</p>
<p>It relies on metadata from Module::Install::RDF.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
