---
title: "FFI::Platypus::Lang::ASM(3)"
name: "ffi-platypus-lang-asm"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-lang-asm/"
description: "FFI::Platypus::Lang::ASM – Documentation and tools for using Platypus with the Assembly"
---

<p>FFI::Platypus::Lang::ASM – Documentation and tools for using Platypus with the Assembly</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Platypus 2.00;
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 2 );
 $ffi-&gt;lang('ASM');</code></pre><h2>DESCRIPTION</h2>
<p>Setting your lang to &quot;ASM&quot; includes no native type aliases, so types like &quot;int&quot; or &quot;unsigned long&quot; will not work. You need to specify instead &quot;sint32&quot; or &quot;sint64&quot;. Although intended for use with Assembly it could also be used for other languages if you did not want to use the normal C aliases for native types.</p>
<p>This document will one day include information on bundling Assembly with your Perl / FFI / Platypus distribution. Pull requests welcome!</p> <h2>METHODS</h2> <h3>native_type_map</h3>
<pre> my $hashref = FFI::Platypus::Lang::ASM-&gt;native_type_map;
</pre>
<p>This returns an empty hash reference. For other languages it returns a hash reference that defines the aliases for the types normally used for that language.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>The Core Platypus documentation.</dd> 
<dt>FFI::Platypus::Lang</dt> 
<dd>Includes a list of other language plugins for Platypus.</dd>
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
