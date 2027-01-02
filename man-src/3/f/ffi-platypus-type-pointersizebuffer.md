---
title: "FFI::Platypus::Type::PointerSizeBuffer(3)"
name: "ffi-platypus-type-pointersizebuffer"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-type-pointersizebuffer/"
description: "FFI::Platypus::Type::PointerSizeBuffer – Convert string scalar to a buffer as a pointer / size_t combination"
---

<p>FFI::Platypus::Type::PointerSizeBuffer – Convert string scalar to a buffer as a pointer / size_t combination</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<p>In your C code:</p><pre><code> void
 function_with_buffer(void *pointer, size_t size)
 {
   ...
 }</code></pre><p>In your Platypus::FFI code:</p><pre><code> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 $ffi-&gt;load_custom_type('::PointerSizeBuffer' =&gt; 'buffer');
 
 $ffi-&gt;attach(function_with_buffer =&gt; ['buffer'] =&gt; 'void');
 my $string = "content of buffer";
 function_with_buffer($string);</code></pre><h2>DESCRIPTION</h2>
<p>A common pattern in C code is to pass in a region of memory as a buffer, consisting of a pointer and a size of the memory region. In Perl, string scalars also point to a contiguous series of bytes that has a size, so when interfacing with C libraries it is handy to be able to pass in a string scalar as a pointer / size buffer pair.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>Main Platypus documentation.</dd> 
<dt>FFI::Platypus::Type</dt> 
<dd>Platypus types documentation.</dd>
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
