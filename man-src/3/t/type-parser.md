---
title: "Type::Parser(3)"
name: "type-parser"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-parser/"
description: "Type::Parser – parse type constraint strings"
---

<p>Type::Parser – parse type constraint strings</p> <h2>SYNOPSIS</h2>
<pre><code> use v5.10;
 use strict;
 use warnings;
 
 use Type::Parser qw( eval_type );
 use Type::Registry;
 
 my $reg = Type::Registry-&gt;for_me;
 $reg-&gt;add_types("Types::Standard");
 
 my $type = eval_type("Int | ArrayRef[Int]", $reg);
 
 $type-&gt;check(10);        # true
 $type-&gt;check([1..4]);    # true
 $type-&gt;check({foo=&gt;1});  # false</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Generally speaking, you probably don't want to be using this module directly. Instead use the &quot;lookup&quot; method from Type::Registry which wraps it.</p> <h3>Functions</h3>
<dl> 
<dt>parse($string)</dt> 
<dd>Parse the type constraint string into something like an AST. <p>If called in list context, also returns any &quot;tail&quot; found on the original string.</p> </dd> 
<dt>&quot;extract_type($string, $registry)&quot;</dt> 
<dd>Compile a type constraint string into a Type::Tiny object. <p>If called in list context, also returns any &quot;tail&quot; found on the original string.</p> </dd> 
<dt>&quot;eval_type($string, $registry)&quot;</dt> 
<dd>Compile a type constraint string into a Type::Tiny object. <p>Throws an error if the &quot;tail&quot; contains any non-whitespace character.</p> </dd>
</dl> <h3>Constants</h3>
<p>The following constants correspond to values returned by &quot;$token-&gt;type&quot;.</p>
<dl> 
<dt>&quot;TYPE&quot;</dt> 
 
<dt>&quot;QUOTELIKE&quot;</dt> 
 
<dt>&quot;STRING&quot;</dt> 
 
<dt>&quot;HEXNUM&quot;</dt> 
 
<dt>&quot;CLASS&quot;</dt> 
 
<dt>&quot;L_BRACKET&quot;</dt> 
 
<dt>&quot;R_BRACKET&quot;</dt> 
 
<dt>&quot;COMMA&quot;</dt> 
 
<dt>&quot;SLURPY&quot;</dt> 
 
<dt>&quot;UNION&quot;</dt> 
 
<dt>&quot;INTERSECT&quot;</dt> 
 
<dt>&quot;SLASH&quot;</dt> 
 
<dt>&quot;NOT&quot;</dt> 
 
<dt>&quot;L_PAREN&quot;</dt> 
 
<dt>&quot;R_PAREN&quot;</dt> 
 
<dt>&quot;MYSTERY&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Registry.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
