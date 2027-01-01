---
title: "Error::TypeTiny::WrongNumberOfParameters(3)"
name: "error-typetiny-wrongnumberofparameters"
section: "3"
letter: "e"
url: "/docs/linux/man/3-error-typetiny-wrongnumberofparameters/"
description: "Error::TypeTiny::WrongNumberOfParameters – exception for Type::Params"
---

<p>Error::TypeTiny::WrongNumberOfParameters – exception for Type::Params</p> <h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Thrown when a Type::Params compiled check is called with the wrong number of parameters.</p>
<p>Also thrown by various parameterizable type constraints under similar circumstances. For example, the &quot;HashRef[Int]&quot; makes sense, but &quot;HashRef[Int, {}]&quot; does not.</p>
<p>This package inherits from Error::TypeTiny; see that for most documentation. Major differences are listed below:</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;minimum&quot;</dt> 
<dd>The minimum expected number of parameters.</dd> 
<dt>&quot;maximum&quot;</dt> 
<dd>The maximum expected number of parameters.</dd> 
<dt>&quot;got&quot;</dt> 
<dd>The number of parameters actually passed to the compiled check.</dd> 
<dt>&quot;target&quot;</dt> 
<dd>A short string describing what there was the wrong number of parameters for.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;has_minimum&quot;, &quot;has_maximum&quot;, &quot;has_target&quot;</dt> 
<dd>Predicate methods.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Error::TypeTiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
