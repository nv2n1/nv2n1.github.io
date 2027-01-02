---
title: "FFI::Platypus::TypeParser::Version1(3)"
name: "ffi-platypus-typeparser-version1"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-typeparser-version1/"
description: "FFI::Platypus::TypeParser::Version1 – FFI Type Parser Version One"
---

<p>FFI::Platypus::TypeParser::Version1 – FFI Type Parser Version One</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Platypus 1.00;
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 1 );
 $ffi-&gt;type('record(Foo::Bar)' =&gt; 'foo_bar_t');
 $ffi-&gt;type('record(Foo::Bar)*' =&gt; 'foo_bar_ptr');
 $ffi-&gt;type('opaque' =&gt; 'baz_t');
 $ffi-&gt;type('bar_t*' =&gt; 'baz_ptr');</code></pre><h2>DESCRIPTION</h2>
<p>This documents the second (version 1) type parser for FFI::Platypus. This type parser was included with FFI::Platypus starting with version 0.91 in an experimental capability, and 1.00 as a stable interface. Starting with version 1.00 the main FFI::Platypus documentation describes the version 1 API and you can refer to FFI::Platypus::TypeParser::Version0 for details on the version0 API.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>The core FFI::Platypus documentation.</dd> 
<dt>FFI::Platypus::TypeParser::Version0</dt> 
<dd>The API 0.02 type parser.</dd>
</dl> <h2>AUTHOR</h2>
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
