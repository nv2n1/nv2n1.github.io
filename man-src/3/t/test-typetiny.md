---
title: "Test::TypeTiny(3)"
name: "test-typetiny"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-typetiny/"
description: "Test::TypeTiny – useful functions for testing the efficacy of type constraints"
---

<p>Test::TypeTiny – useful functions for testing the efficacy of type constraints</p> <h2>SYNOPSIS</h2>
<pre><code>   use strict;
   use warnings;
   use Test::More;
   use Test::TypeTiny;
   
   use Types::Mine qw(Integer Number);
   
   should_pass(1, Integer);
   should_pass(-1, Integer);
   should_pass(0, Integer);
   should_fail(2.5, Integer);
   
   ok_subtype(Number, Integer);
   
   done_testing;</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>Test::TypeTiny provides a few handy functions for testing type constraints.</p> <h3>Functions</h3>
<dl> 
<dt>&quot;should_pass($value, $type, $test_name)&quot;</dt> 
 
<dt>&quot;should_pass($value, $type)&quot;</dt> 
<dd>Test that passes iff $value passes &quot;$type-&gt;check&quot;.</dd> 
<dt>&quot;should_fail($value, $type, $test_name)&quot;</dt> 
 
<dt>&quot;should_fail($value, $type)&quot;</dt> 
<dd>Test that passes iff $value fails &quot;$type-&gt;check&quot;.</dd> 
<dt>&quot;ok_subtype($type, @subtypes)&quot;</dt> 
<dd>Test that passes iff all @subtypes are subtypes of $type.</dd> 
<dt>&quot;EXTENDED_TESTING&quot;</dt> 
<dd>Exportable boolean constant.</dd> 
<dt>matchfor(@things)</dt> 
<dd>Assistant for matching exceptions. Not exported by default. See also Test::Fatal::matchfor.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>If the &quot;EXTENDED_TESTING&quot; environment variable is set to true, this module will promote each &quot;should_pass&quot; or &quot;should_fail&quot; test into a subtest block and test the type constraint in both an inlined and non-inlined manner.</p>
<p>This variable must be set at compile time (i.e. before this module is loaded).</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Tiny.</p>
<p>For an alternative to &quot;should_pass&quot;, see Test::Deep::Type which will happily accept a Type::Tiny type constraint instead of a MooseX::Types one.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
