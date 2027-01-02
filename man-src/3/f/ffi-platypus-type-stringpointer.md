---
title: "FFI::Platypus::Type::StringPointer(3)"
name: "ffi-platypus-type-stringpointer"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-type-stringpointer/"
description: "FFI::Platypus::Type::StringPointer – Convert a pointer to a string and back"
---

<p>FFI::Platypus::Type::StringPointer – Convert a pointer to a string and back</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<p>In your C code:</p><pre><code> void
 string_pointer_argument(const char **string)
 {
   ...
 }
 const char **
 string_pointer_return(void)
 {
   ...
 }</code></pre><p>In your Platypus::FFI code:</p><pre><code> use FFI::Platypus 2.00;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 $ffi-&gt;load_custom_type('::StringPointer' =&gt; 'string_pointer');
 
 $ffi-&gt;attach(string_pointer_argument =&gt; ['string_pointer'] =&gt; 'void');
 $ffi-&gt;attach(string_pointer_return   =&gt; [] =&gt; 'string_pointer');
 
 my $string = "foo";
 
 string_pointer_argument(\$string); # $string may be modified
 
 $ref = string_pointer_return();
 
 print $$ref;  # print the string pointed to by $ref</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE</b>: As of version 0.61, this custom type is now deprecated since pointers to strings are supported in the FFI::Platypus directly without custom types.</p>
<p>This module provides a FFI::Platypus custom type for pointers to strings.</p> <h2>SEE ALSO</h2>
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
