---
title: "Error::TypeTiny::Assertion(3)"
name: "error-typetiny-assertion"
section: "3"
letter: "e"
url: "/docs/linux/man/3-error-typetiny-assertion/"
description: "Error::TypeTiny::Assertion – exception when a value fails a type constraint"
---

<p>Error::TypeTiny::Assertion – exception when a value fails a type constraint</p> <h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This exception is thrown when a value fails a type constraint assertion.</p>
<p>This package inherits from Error::TypeTiny; see that for most documentation. Major differences are listed below:</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;type&quot;</dt> 
<dd>The type constraint that was checked against. Weakened links are involved, so this may end up being &quot;undef&quot;.</dd> 
<dt>&quot;value&quot;</dt> 
<dd>The value that was tested.</dd> 
<dt>&quot;varname&quot;</dt> 
<dd>The name of the variable that was checked, if known. Defaults to '$_'.</dd> 
<dt>&quot;attribute_name&quot;</dt> 
<dd>If this exception was thrown as the result of an isa check or a failed coercion for a Moo attribute, then this will tell you which attribute (if your Moo is new enough). <p>(Hopefully one day this will support other OO frameworks.)</p> </dd> 
<dt>&quot;attribute_step&quot;</dt> 
<dd>If this exception was thrown as the result of an isa check or a failed coercion for a Moo attribute, then this will contain either &quot;isa check&quot; or &quot;coercion&quot; to indicate which went wrong (if your Moo is new enough). <p>(Hopefully one day this will support other OO frameworks.)</p> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;has_type&quot;, &quot;has_attribute_name&quot;, &quot;has_attribute_step&quot;</dt> 
<dd>Predicate methods.</dd> 
<dt>&quot;message&quot;</dt> 
<dd>Overridden to add &quot;varname&quot; to the message if defined.</dd> 
<dt>&quot;explain&quot;</dt> 
<dd>Attempts to explain why the value did not pass the type constraint. Returns an arrayref of strings providing step-by-step reasoning; or returns undef if no explanation is possible.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Error::TypeTiny.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
