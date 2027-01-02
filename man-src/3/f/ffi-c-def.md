---
title: "FFI::C::Def(3)"
name: "ffi-c-def"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c-def/"
description: "FFI::C::Def – Data definition for FFI"
---

<p>FFI::C::Def – Data definition for FFI</p> <h2>VERSION</h2>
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
<p>This class is the base class for all def classes in the FFI::C collection. The def classes are for defining C &quot;struct&quot;, &quot;union&quot; and array types that can be used from Perl and passed to C via FFI::Platypus.</p>
<p>You don't create an instance of this class directly, rather one of the subclasses: FFI::C::StructDef, FFI::C::UnionDef, FFI::C::ArrayDef.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $def = FFI::C::StructDef-&gt;new(%opts);
 my $def = FFI::C::StructDef-&gt;new($ffi, %opts);
 my $def = FFI::C::UnionDef-&gt;new(%opts);
 my $def = FFI::C::UnionDef-&gt;new($ffi, %opts);
 my $def = FFI::C::ArrayDef-&gt;new(%opts);
 my $def = FFI::C::ArrayDef-&gt;new($ffi, %opts);
</pre>
<p>The constructor for this class shouldn't be invoked directly. If you try and exception will be thrown.</p>
<p>For subclasses, the first argument should be the FFI::Platypus instance that you want to use with the def. If you do not provide it, then one will be created internally for you. All def classes accept these standard options:</p>
<dl> 
<dt>name</dt> 
<dd>The FFI::Platypus alias for this def. This name can be used in function signatures when creating or attaching functions in FFI::Platypus.</dd> 
<dt>class</dt> 
<dd>The Perl class for this def. The Perl class can be used to create an instance of this def instead of invoking the &quot;create&quot; method below.</dd> 
<dt>members</dt> 
<dd>This is an array reference, which specifies the member fields for the def. How exactly it works depends on the subclass, so see the documentation for the specific def class that you are using.</dd> 
<dt>nullable</dt> 
<dd>If true, then the type can be &quot;undef&quot; when passed into C. &quot;undef&quot; will be translated to &quot;NULL&quot;.</dd>
</dl> <h2>METHODS</h2> <h3>ffi</h3>
<pre> my $ffi = $def-&gt;ffi;
</pre>
<p>Returns the FFI::Platypus instance used by this def.</p> <h3>name</h3>
<pre> my $name = $def-&gt;name;
</pre>
<p>Return the FFI::Platypus alias for this def. This name can be used in function signatures when creating or attaching functions in FFI::Platypus.</p> <h3>class</h3>
<pre> my $class = $def-&gt;class;
</pre>
<p>Returns the Perl class for this def, if one was specified. The Perl class can be used to create an instance of this def instead of invoking the &quot;create&quot; method below.</p> <h3>size</h3>
<pre> my $size = $def-&gt;size;
</pre>
<p>Returns the size of the def in bytes.</p> <h3>align</h3>
<pre> my $align = $def-&gt;align;
</pre>
<p>Returns the alignment in bytes of the def.</p> <h3>nullable</h3>
<pre> my $bool = $def-&gt;nullable;
</pre>
<p>Returns true if &quot;undef&quot; is allowed to be passed in to C functions. &quot;undef&quot; will be translated to &quot;NULL&quot;.</p> <h3>create</h3>
<pre> my $instance = $def-&gt;create;
 my $instance = $def-&gt;class-&gt;new;  # if class was specified
</pre>
<p>Creates an instance of the def.</p> <h2>SEE ALSO</h2>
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
