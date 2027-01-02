---
title: "FFI::C::Struct(3)"
name: "ffi-c-struct"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c-struct/"
description: "FFI::C::Struct – Structured data instance for FFI"
---

<p>FFI::C::Struct – Structured data instance for FFI</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::C::StructDef;
 
 my $def = FFI::C::StructDef-&gt;new(
   name  =&gt; 'color_t',
   class =&gt; 'Color',
   members =&gt; [
     red   =&gt; 'uint8',
     green =&gt; 'uint8',
     blue  =&gt; 'uint8',
   ],
 );
 
 my $red = $def-&gt;create({ red =&gt; 255 });    # creates a FFI::C::Stuct
 
 printf "[%02x %02x %02x]\n", $red-&gt;red, $red-&gt;green, $red-&gt;blue;  # [ff 00 00]
 
 # that red is too bright!
 $red-&gt;red(200);
 
 printf "[%02x %02x %02x]\n", $red-&gt;red, $red-&gt;green, $red-&gt;blue;  # [c8 00 00]
 
 
 my $green = Color-&gt;new({ green =&gt; 255 });  # creates a FFI::C::Stuct
 
 printf "[%02x %02x %02x]\n", $green-&gt;red, $green-&gt;green, $green-&gt;blue;  # [00 ff 00]</code></pre><h2>DESCRIPTION</h2>
<p>This class represents an instance of a C &quot;struct&quot;. This class can be created using &quot;new&quot; on the generated class, if that was specified for the FFI::C::StructDef, or by using the &quot;create&quot; method on FFI::C::StructDef.</p>
<p>For each member defined in the FFI::C::StructDef there is an accessor for the FFI::C::Struct instance.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> FFI::C::StructDef-&gt;new( class =&gt; 'User::Struct::Class', ... );
 my $instance = User::Struct::Class-&gt;new;
</pre>
<p>Creates a new instance of the &quot;struct&quot;.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>FFI::C</dt> 
 
<dt>FFI::C::Array</dt> 
 
<dt>FFI::C::ArrayDef</dt> 
 
<dt>FFI::C::Def</dt> 
 
<dt>FFI::C::File</dt> 
 
<dt>FFI::C::PosixFile</dt> 
 
<dt>FFI::C::Struct</dt> 
 
<dt>FFI::C::StructDef</dt> 
 
<dt>FFI::C::Union</dt> 
 
<dt>FFI::C::UnionDef</dt> 
 
<dt>FFI::C::Util</dt> 
 
<dt>FFI::Platypus::Record</dt> 

</dl> <h2>AUTHOR</h2>
<p>Graham Ollis &lt;plicease@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
