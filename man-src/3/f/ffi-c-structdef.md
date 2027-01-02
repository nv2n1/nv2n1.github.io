---
title: "FFI::C::StructDef(3)"
name: "ffi-c-structdef"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c-structdef/"
description: "FFI::C::StructDef – Structured data definition for FFI"
---

<p>FFI::C::StructDef – Structured data definition for FFI</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<p>In your C code:</p><pre><code> #include &lt;stdint.h&gt;
 #include &lt;stdio.h&gt;
 
 typedef struct {
   uint8_t red;
   uint8_t green;
   uint8_t blue;
 } color_t;
 
 void
 print_color(color_t *c)
 {
   printf("[%02x %02x %02x]\n",
     c-&gt;red,
     c-&gt;green,
     c-&gt;blue
   );
 }</code></pre><p>In your Perl code:</p><pre><code> use FFI::Platypus 1.00;
 use FFI::C::StructDef;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 1 );
 # See FFI::Platypus::Bundle for how bundle works.
 $ffi-&gt;bundle;
 
 my $def = FFI::C::StructDef-&gt;new(
   $ffi,
   name  =&gt; 'color_t',
   class =&gt; 'Color',
   members =&gt; [
     red   =&gt; 'uint8',
     green =&gt; 'uint8',
     blue  =&gt; 'uint8',
   ],
 );
 
 my $red = Color-&gt;new({ red =&gt; 255 });
 
 my $green = Color-&gt;new({ green =&gt; 255 });
 
 $ffi-&gt;attach( print_color =&gt; ['color_t'] );
 
 print_color($red);   # [ff 00 00]
 print_color($green); # [00 ff 00]
 
 # that red is a tad bright!
 $red-&gt;red( 200 );
 
 print_color($red);   # [c8 00 00]</code></pre><h2>DESCRIPTION</h2>
<p>This class creates a def for a C &quot;struct&quot;.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $def = FFI::C::StructDef-&gt;new(%opts);
 my $def = FFI::C::StructDef-&gt;new($ffi, %opts);
</pre>
<p>For standard def options, see FFI::C::Def.</p>
<dl> 
<dt>members</dt> 
<dd>This should be an array reference containing name, type pairs, in the order that they will be stored in the struct.</dd> 
<dt>trim_string</dt> 
<dd>If true, fixed-length strings should be treated as null terminated strings and be trimmed.</dd>
</dl> <h2>METHODS</h2> <h3>create</h3>
<pre> my $instance = $def-&gt;create;
 my $instance = $def-&gt;class-&gt;new;          # if class was specified
 my $instance = $def-&gt;create(\%init);
 my $instance = $def-&gt;class-&gt;new(\%init);  # if class was specified
</pre>
<p>This creates an instance of the &quot;struct&quot;, returns a FFI::C::Struct.</p>
<p>You can optionally initialize member values using %init.</p> <h3>trim_string</h3>
<pre> my $bool = $def-&gt;trim_string;
</pre>
<p>Returns true if fixed-length strings should be treated as null terminated strings and be trimmed.</p> <h2>SEE ALSO</h2>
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
