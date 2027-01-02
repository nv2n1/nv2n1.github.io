---
title: "Scalar::Does::MooseTypes(3)"
name: "scalar-does-moosetypes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-scalar-does-moosetypes/"
description: "Scalar::Does::MooseTypes – (DEPRECATED) additional constants for Scalar::Does, inspired by the built-in Moose type constraints"
---

<p>Scalar::Does::MooseTypes – (DEPRECATED) additional constants for Scalar::Does, inspired by the built-in Moose type constraints</p> <h2>SYNOPSIS</h2>
<pre><code>  use 5.010;
  use Scalar::Does qw(does);
  use Scalar::Does::MooseTypes -all;
  
  my $var = [];
  if (does $var, ArrayRef) {
    say "It's an arrayref!";
  }</code></pre><h2>STATUS</h2>
<p>This module is deprecated; use Types::Standard instead:</p>

<pre>  use 5.010;
  use Scalar::Does qw(does);
  use Types::Standard qw(ArrayRef);
  
  my $var = [];
  if (does $var, ArrayRef) {
    say &quot;It's an arrayref!&quot;;
  }
</pre> <h2>DESCRIPTION</h2> <h3>Constants</h3>
<dl> 
<dt>&quot;Any&quot;</dt> 
 
<dt>&quot;Item&quot;</dt> 
 
<dt>&quot;Bool&quot;</dt> 
 
<dt>&quot;Undef&quot;</dt> 
 
<dt>&quot;Defined&quot;</dt> 
 
<dt>&quot;Value&quot;</dt> 
 
<dt>&quot;Str&quot;</dt> 
 
<dt>&quot;Num&quot;</dt> 
 
<dt>&quot;Int&quot;</dt> 
 
<dt>&quot;ClassName&quot;</dt> 
 
<dt>&quot;RoleName&quot;</dt> 
 
<dt>&quot;Ref&quot;</dt> 
 
<dt>&quot;ScalarRef&quot;</dt> 
 
<dt>&quot;ArrayRef&quot;</dt> 
 
<dt>&quot;HashRef&quot;</dt> 
 
<dt>&quot;CodeRef&quot;</dt> 
 
<dt>&quot;RegexpRef&quot;</dt> 
 
<dt>&quot;GlobRef&quot;</dt> 
 
<dt>&quot;FileHandle&quot;</dt> 
 
<dt>&quot;Object&quot;</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Types::Standard.</p>
<p>Scalar::Does, Moose::Util::TypeConstraints.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2014, 2017 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
