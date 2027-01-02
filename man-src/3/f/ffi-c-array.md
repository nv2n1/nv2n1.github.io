---
title: "FFI::C::Array(3)"
name: "ffi-c-array"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-c-array/"
description: "FFI::C::Array – Array instance for FFI"
---

<p>FFI::C::Array – Array instance for FFI</p> <h2>VERSION</h2>
<p>version 0.15</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::C::ArrayDef;
 use FFI::C::StructDef;
 
 my $point_def = FFI::C::StructDef-&gt;new(
   name  =&gt; 'point_t',
   class =&gt; 'Point',
   members =&gt; [
     x =&gt; 'double',
     y =&gt; 'double',
   ],
 );
 
 my $rect_def = FFI::C::ArrayDef-&gt;new(
   name    =&gt; 'rectangle_t',
   class   =&gt; 'Rectangle',
   members =&gt; [
     $point_def, 2,
   ]
 );
 
 # create a rectangle using the def's create method
 my $square = $rect_def-&gt;create([
   { x =&gt; 1.0, y =&gt; 1.0 },
   { x =&gt; 2.0, y =&gt; 2.0 },
 ]);
 
 printf "[[%d %d][%d %d]]\n",
   $square-&gt;[0]-&gt;x, $square-&gt;[0]-&gt;y,
   $square-&gt;[1]-&gt;x, $square-&gt;[1]-&gt;y;   # [[1 1][2 2]]
 
 # move square by 1 on the x axis
 $square-&gt;[$_]-&gt;x( $square-&gt;[$_]-&gt;x + 1 ) for 0..1;
 
 printf "[[%d %d][%d %d]]\n",
   $square-&gt;[0]-&gt;x, $square-&gt;[0]-&gt;y,
   $square-&gt;[1]-&gt;x, $square-&gt;[1]-&gt;y;   # [[2 1][3 2]]
 
 # Create a rectangle using the generated class
 my $rect = Rectangle-&gt;new;
 $rect-&gt;[0]-&gt;x(1.0);
 $rect-&gt;[0]-&gt;y(1.0);
 $rect-&gt;[1]-&gt;x(2.0);
 $rect-&gt;[1]-&gt;y(3.0);</code></pre><h2>DESCRIPTION</h2>
<p>This class represents an instance of a C an array. This class can be created using &quot;new&quot; on the generated class, if that was specified for the FFI::C::ArrayDef, or by using the &quot;create&quot; method on FFI::C::ArrayDef.</p>
<p>Each element of the array can be accessed using the &quot;get&quot; method below, or by using the object as an array reference, thanks to magical Perl ties.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> FFI::C::ArrayDef-&gt;new( class =&gt; 'User::Array::Class', ... );
 my $instance = User::Array::Class-&gt;new;
 my $instance = User::Array::Class-&gt;new($count);
</pre>
<p>Creates a new instance of the array. If $count is specified, that will be used as the element count, overriding the count defined by the def. If the def did not specify a count then you MUST provide a count.</p> <h2>METHODS</h2> <h3>get</h3>
<pre> my $element = $instance-&gt;get($index);
 my $element = $instance-&gt;[$index];
</pre>
<p>Gets the element at the given $index.</p> <h3>count</h3>
<pre> my $count = $instance-&gt;count;
</pre>
<p>Returns the number of elements in the array, if known.</p> <h3>tie</h3>
<pre> my $arrayref = $instance-&gt;tie;
</pre>
<p>Returns a Perl array reference tied to the C array.</p> <h2>SEE ALSO</h2>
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
