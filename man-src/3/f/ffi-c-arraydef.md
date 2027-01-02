---
title: "FFI::C::ArrayDef(3)"
name: "ffi-c-arraydef"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c-arraydef/"
description: "FFI::C::ArrayDef – Array data definition for FFI"
---

<p>FFI::C::ArrayDef – Array data definition for FFI</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<p>In your C code:</p><pre><code> #include &lt;stdio.h&gt;
 
 typedef struct {
   double x, y;
 } point_t;
 
 void
 print_rectangle(point_t rec[2])
 {
   printf("[[%g %g] [%g %g]]\n",
     rec[0].x, rec[0].y,
     rec[1].x, rec[1].y
   );
 }</code></pre><p>In your Perl code:</p><pre><code> use FFI::Platypus 1.00;
 use FFI::C::ArrayDef;
 use FFI::C::StructDef;
 
 my $ffi = FFI::Platypus-&gt;new( api =&gt; 1 );
 # See FFI::Platypus::Bundle for how bundle works.
 $ffi-&gt;bundle;
 
 my $point_def = FFI::C::StructDef-&gt;new(
   $ffi,
   name  =&gt; 'point_t',
   class =&gt; 'Point',
   members =&gt; [
     x =&gt; 'double',
     y =&gt; 'double',
   ],
 );
 
 my $rect_def = FFI::C::ArrayDef-&gt;new(
   $ffi,
   name    =&gt; 'rectangle_t',
   class   =&gt; 'Rectangle',
   members =&gt; [
     $point_def, 2,
   ]
 );
 
 $ffi-&gt;attach( print_rectangle =&gt; ['rectangle_t'] );
 
 my $rect = Rectangle-&gt;new([
   { x =&gt; 1.5,  y =&gt; 2.0  },
   { x =&gt; 3.14, y =&gt; 11.0 },
 ]);
 
 print_rectangle($rect);  # [[1.5 2] [3.14 11]]
 
 # move rectangle on the y axis
 $rect-&gt;[$_]-&gt;y( $rect-&gt;[$_]-&gt;y + 1.0 ) for 0..1;
 
 print_rectangle($rect);  # [[1.5 3] [3.14 12]]</code></pre><h2>DESCRIPTION</h2>
<p>This class creates a def for a C array of structured data. Usually the def contains a FFI::C::StructDef or FFI::C::UnionDef and optionally a number of elements.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $def = FFI::C::ArrayDef-&gt;new(%opts);
 my $def = FFI::C::ArrayDef-&gt;new($ffi, %opts);
</pre>
<p>For standard def options, see FFI::C::Def.</p>
<dl> 
<dt>members</dt> 
<dd>This should be an array reference the member type, and optionally the number of elements. Examples:  <pre> my $struct = FFI::C::StructDef-&gt;new(...);
 
 my $fixed = FFI::C::ArrayDef-&gt;new(
   members =&gt; [ $struct, 10 ],
 );
 
 my $var = FFI::C::ArrayDef-&gt;new(
   members =&gt; [ $struct ],
 );
    </pre> </dd>
</dl> <h2>METHODS</h2> <h3>create</h3>
<pre> my $instance = $def-&gt;create;
 my $instance = $def-&gt;class-&gt;new;          # if class was specified
 my $instance = $def-&gt;create($count);
 my $instance = $def-&gt;class-&gt;new($count);  # if class was specified
 my $instance = $def-&gt;create(\@init);
 my $instance = $def-&gt;class-&gt;new(\@init);  # if class was specified
</pre>
<p>This creates an instance of the array. If $count is given, this is used for the element count, possibly overriding what was specified when the def was created. If the def doesn't have an element count specified, then you MUST provide it here. Returns a FFI::C::Array.</p>
<p>You can optionally initialize member values using @init.</p> <h2>SEE ALSO</h2>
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
