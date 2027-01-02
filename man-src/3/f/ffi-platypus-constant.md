---
title: "FFI::Platypus::Constant(3)"
name: "ffi-platypus-constant"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-constant/"
description: "FFI::Platypus::Constant – Define constants in C space for Perl"
---

<p>FFI::Platypus::Constant – Define constants in C space for Perl</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<p>"ffi/foo.c":</p><pre><code> #include &lt;ffi_platypus_bundle.h&gt;
 
 void
 ffi_pl_bundle_constant(const char *package, ffi_platypus_constant_t *c)
 {
   c-&gt;set_str("FOO", "BAR");       /* sets $package::FOO to "BAR" */
   c-&gt;set_str("ABC::DEF", "GHI");  /* sets ABC::DEF to GHI        */
 }</code></pre><p>"lib/Foo.pm":</p><pre><code> package Foo;
 
 use strict;
 use warnings;
 use FFI::Platypus 2.00;
 use Exporter qw( import );
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 # sets constants Foo::FOO and ABC::DEF from C
 $ffi-&gt;bundle;
 
 1;</code></pre><h2>DESCRIPTION</h2>
<p>The Platypus bundle interface (see FFI::Platypus::Bundle) has an entry point &quot;ffi_pl_bundle_constant&quot; that lets you define constants in Perl space from C.</p>

<pre> void ffi_pl_bundle_constant(const char *package, ffi_platypus_constant_t *c);
</pre>
<p>The first argument &quot;package&quot; is the name of the Perl package. The second argument &quot;c&quot; is a struct with function pointers that lets you define constants of different types. The first argument for each function is the name of the constant and the second is the value. If &quot;::&quot; is included in the constant name then it will be defined in that package space. If it isn't then the constant will be defined in whichever package called &quot;bundle&quot;.</p>
<dl> 
<dt>set_str</dt> 
<dd> <pre> c-&gt;set_str(name, value);
    </pre> <p>Sets a string constant.</p> </dd> 
<dt>set_sint</dt> 
<dd> <pre> c-&gt;set_sint(name, value);
    </pre> <p>Sets a 64-bit signed integer constant.</p> </dd> 
<dt>set_uint</dt> 
<dd> <pre> c-&gt;set_uint(name, value);
    </pre> <p>Sets a 64-bit unsigned integer constant.</p> </dd> 
<dt>set_double</dt> 
<dd> <pre> c-&gt;set_double(name, value);
    </pre> <p>Sets a double precision floating point constant.</p> </dd>
</dl> <h3>Example</h3>
<p>Suppose you have a header file &quot;myheader.h&quot;:</p>

<pre> #ifndef MYHEADER_H
 #define MYHEADER_H
 
 #define MYVERSION_STRING &quot;1.2.3&quot;
 #define MYVERSION_MAJOR 1
 #define MYVERSION_MINOR 2
 #define MYVERSION_PATCH 3
 
 enum {
   MYBAD = -1,
   MYOK  = 1
 };
 
 #define MYPI 3.14
 
 #endif
</pre>
<p>You can define these constants from C:</p>

<pre> #include &lt;ffi_platypus_bundle.h&gt;
 #include &quot;myheader.h&quot;
 
 void ffi_pl_bundle_constant(const char *package, ffi_platypus_constant_t *c)
 {
   c-&gt;set_str(&quot;MYVERSION_STRING&quot;, MYVERSION_STRING);
   c-&gt;set_uint(&quot;MYVERSION_MAJOR&quot;, MYVERSION_MAJOR);
   c-&gt;set_uint(&quot;MYVERSION_MINOR&quot;, MYVERSION_MINOR);
   c-&gt;set_uint(&quot;MYVERSION_PATCH&quot;, MYVERSION_PATCH);
   c-&gt;set_sint(&quot;MYBAD&quot;, MYBAD);
   c-&gt;set_sint(&quot;MYOK&quot;, MYOK);
   c-&gt;set_double(&quot;MYPI&quot;, MYPI);
 }
</pre>
<p>Your Perl code doesn't have to do anything when calling bundle:</p>

<pre> package Const;
 
 use strict;
 use warnings;
 use FFI::Platypus 2.00;
 
 {
   my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
   $ffi-&gt;bundle;
 }
 
 1;
</pre> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Bakkiaraj Murugesan (bakkiaraj)</p>
<p>Dylan Cali (calid)</p>
<p>pipcet</p>
<p>Zaki Mughal (zmughal)</p>
<p>Fitz Elliott (felliott)</p>
<p>Vickenty Fesunov (vyf)</p>
<p>Gregor Herrmann (gregoa)</p>
<p>Shlomi Fish (shlomif)</p>
<p>Damyan Ivanov</p>
<p>Ilya Pavlov (Ilya33)</p>
<p>Petr Písař (ppisar)</p>
<p>Mohammad S Anwar (MANWAR)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>Meredith (merrilymeredith, MHOWARD)</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Eric Brine (IKEGAMI)</p>
<p>szTheory</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Pete Houston (openstrike, HOUSTON)</p>
<p>Lukas Mai (MAUKE)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
