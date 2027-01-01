---
title: "Error::TypeTiny::Compilation(3)"
name: "error-typetiny-compilation"
section: "3"
letter: "e"
url: "/docs/linux/man/3-error-typetiny-compilation/"
description: "Error::TypeTiny::Compilation – exception for Eval::TypeTiny"
---

<p>Error::TypeTiny::Compilation – exception for Eval::TypeTiny</p> <h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Thrown when compiling a closure fails. Common causes are problems with inlined type constraints, and syntax errors when coercions are given as strings of Perl code.</p>
<p>This package inherits from Error::TypeTiny; see that for most documentation. Major differences are listed below:</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;code&quot;</dt> 
<dd>The Perl source code being compiled.</dd> 
<dt>&quot;environment&quot;</dt> 
<dd>Hashref of variables being closed over.</dd> 
<dt>&quot;errstr&quot;</dt> 
<dd>Error message from Perl compiler.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Error::TypeTiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
