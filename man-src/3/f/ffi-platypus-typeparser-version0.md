---
title: "FFI::Platypus::TypeParser::Version0(3)"
name: "ffi-platypus-typeparser-version0"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-platypus-typeparser-version0/"
description: "FFI::Platypus::TypeParser::Version0 – FFI Type Parser Version Zero"
---

<p>FFI::Platypus::TypeParser::Version0 – FFI Type Parser Version Zero</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Platypus;
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 0 );
 $ffi-&gt;type('record(Foo::Bar)' =&gt; 'foo_bar_t');
 $ffi-&gt;type('opaque' =&gt; 'baz_t');
 $ffi-&gt;type('opaque*' =&gt; 'baz_ptr');</code></pre><h2>DESCRIPTION</h2>
<p>This documents the original FFI::Platypus type parser. It was the default and only type parser used by FFI::Platypus starting with version 0.02. Starting with version 1.00 FFI::Platypus comes with a new type parser with design fixes that are not backward compatibility.</p> <h3>Interface differences</h3>
<dl> 
<dt>Pass-by-value records are not allowed</dt> 
<dd>Originally FFI::Platypus only supported passing records as a pointer. The type record(Foo::Bar) actually passes a pointer to the record. In the version 1.00 parser allows record(Foo::Bar) which is pass-by-value (the contents of the record is copied onto the stack) and &quot;record(Foo::Bar)*&quot; which is pass-by-reference or pointer (a pointer to the record is passed to the callee so that it can make modifications to the record). <p>TL;DR record(Foo::Bar) in version 0 is equivalent to &quot;record(Foo::Bar)*&quot; in the version 1 API. There is no equivalent to &quot;record(Foo::Bar)*&quot; in the version 0 API.</p> </dd> 
<dt>decorate aliases of basic types</dt> 
<dd>This is not allowed in the version 0 API:  <pre> $ffi-&gt;type('opaque' =&gt; 'foo_t');    # ok!
 $ffi-&gt;type('foo_t*' =&gt; 'foo_ptr');  # not ok! in version 0, ok! in version 1
    </pre> <p>Instead you need to use the basic type in the second type definition:</p>  <pre> $ffi-&gt;type('opaque' =&gt; 'foo_t');    # ok!
 $ffi-&gt;type('opaque*' =&gt; 'foo_ptr'); # ok!
    </pre> </dd> 
<dt>object types are not allowed</dt> 
<dd> <pre> $ffi-&gt;type('object(Foo::Bar)');   # not ok! in version 0, ok! in version 1
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::Platypus</dt> 
<dd>The core FFI::Platypus documentation.</dd> 
<dt>FFI::Platypus::TypeParser::Version1</dt> 
<dd>The API 1.00 type parser.</dd>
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
