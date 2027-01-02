---
title: "FFI::Platypus::Lang(3)"
name: "ffi-platypus-lang"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-lang/"
description: "FFI::Platypus::Lang – Language specific customizations"
---

<p>FFI::Platypus::Lang – Language specific customizations</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> perldoc FFI::Platypus::Lang;</code></pre><h2>DESCRIPTION</h2>
<p>This namespace is reserved for language specific customizations of FFI::Platypus. This usually involves providing native type maps. It can also involve computing mangled names. The default language is C, and is defined in FFI::Platypus::Lang::C.</p>
<p>This package itself doesn't do anything, it serves only as documentation.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>Platypus itself.</dd> 
<dt>FFI::Platypus::Lang::ASM</dt> 
<dd>This language plugin provides no type aliases, and is intended for use with assembly language or for when no other language plugin is appropriate.</dd> 
<dt>FFI::Platypus::Lang::C</dt> 
<dd>Language plugin for the C programming language.</dd> 
<dt>FFI::Platypus::Lang::Fortran</dt> 
<dd>Non-core language plugin for the Fortran programming language.</dd> 
<dt>FFI::Platypus::Lang::CPP</dt> 
<dd>Non-core language plugin for the C++ programming language.</dd> 
<dt>FFI::Platypus::Lang::Go</dt> 
<dd>Non-core language plugin for the Go programming language.</dd> 
<dt>FFI::Platypus::Lang::Pascal</dt> 
<dd>Non-core language plugin for the Pascal programming language.</dd> 
<dt>FFI::Platypus::Lang::Rust</dt> 
<dd>Non-core language plugin for the Rust programming language.</dd> 
<dt>FFI::Platypus::Lang::Win32</dt> 
<dd>Language plugin for use with the Win32 API.</dd> 
<dt>FFI::Platypus::Lang::Zig</dt> 
<dd>Non-core language plugin for the Zig programming language.</dd>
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
