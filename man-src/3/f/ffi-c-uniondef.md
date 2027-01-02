---
title: "FFI::C::UnionDef(3)"
name: "ffi-c-uniondef"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c-uniondef/"
description: "FFI::C::UnionDef – Union data definition for FFI"
---

<p>FFI::C::UnionDef – Union data definition for FFI</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<p>In your C code:</p><pre><code> #include &lt;stdint.h&gt;
 #include &lt;stdio.h&gt;
 
 typedef union {
   uint8_t  u8;
   uint16_t u16;
   uint32_t u32;
 } anyint_t;
 
 void
 print_anyint_as_u32(anyint_t *any)
 {
   printf("0x%x\n", any-&gt;u32);
 }</code></pre><p>In your Perl code:</p><pre><code> use FFI::Platypus 1.00;
 use FFI::C::UnionDef;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 1 );
 # See FFI::Platypus::Bundle for how bundle works.
 $ffi-&gt;bundle;
 
 my $def = FFI::C::UnionDef-&gt;new(
   $ffi,
   name =&gt; 'anyint_t',
   class =&gt; 'AnyInt',
   members =&gt; [
     u8  =&gt; 'uint8',
     u16 =&gt; 'uint16',
     u32 =&gt; 'uint32',
   ],
 );
 
 $ffi-&gt;attach( print_anyint_as_u32 =&gt; ['anyint_t'] );
 
 my $int = AnyInt-&gt;new({ u8 =&gt; 42 });
 print_anyint_as_u32($int);  # 0x2a on Intel,</code></pre><h2>DESCRIPTION</h2>
<p>This class creates a def for a C &quot;union&quot;.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $def = FFI::C::UnionDef-&gt;new(%opts);
 my $def = FFI::C::UnionDef-&gt;new($ffi, %opts);
</pre>
<p>For standard def options, see FFI::C::Def.</p>
<dl> 
<dt>members</dt> 
<dd>This should be an array reference containing name, type pairs. For a union, the order doesn't matter.</dd>
</dl> <h2>METHODS</h2> <h3>create</h3>
<pre> my $instance = $def-&gt;create;
 my $instance = $def-&gt;class-&gt;new;          # if class was specified
 my $instance = $def-&gt;create(\%init);
 my $instance = $def-&gt;class-&gt;new(\%init);  # if class was specified
</pre>
<p>This creates an instance of the &quot;union&quot;, returns a FFI::C::Union.</p>
<p>You can optionally initialize member values using %init.</p> <h2>SEE ALSO</h2>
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
