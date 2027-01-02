---
title: "FFI::C::Union(3)"
name: "ffi-c-union"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c-union/"
description: "FFI::C::Union – Union data instance for FFI"
---

<p>FFI::C::Union – Union data instance for FFI</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::C::UnionDef;
 
 my $def = FFI::C::UnionDef-&gt;new(
   name =&gt; 'anyint_t',
   class =&gt; 'AnyInt',
   members =&gt; [
     u8  =&gt; 'uint8',
     u16 =&gt; 'uint16',
     u32 =&gt; 'uint32',
   ],
 );
 
 my $int = AnyInt-&gt;new({ u8 =&gt; 42 });
 printf "0x%x\n", $int-&gt;u32;   # 0x2a on Intel</code></pre><h2>DESCRIPTION</h2>
<p>This class represents an instance of a C &quot;union&quot;. This class can be created using &quot;new&quot; on the generated class, if that was specified for the FFI::C::UnionDef, or by using the &quot;create&quot; method on FFI::C::UnionDef.</p>
<p>For each member defined in the FFI::C::UnionDef there is an accessor for the FFI::C::Union instance.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> FFI::C::UnionDef-&gt;new( class =&gt; 'User::Union::Class', ... );
 my $instance = User::Union::Class-&gt;new;
</pre>
<p>Creates a new instance of the &quot;union&quot;.</p> <h2>SEE ALSO</h2>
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
