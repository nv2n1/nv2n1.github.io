---
title: "Math::GSL::VectorComplex(3)"
name: "math-gsl-vectorcomplex"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-vectorcomplex/"
description: "Math::GSL::VectorComplex – Complex Vectors"
---

<p>Math::GSL::VectorComplex – Complex Vectors</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::VectorComplex qw/:all/;
    my $vec1 = Math::GSL::VectorComplex-&gt;new([1 + 2*i, 7*i, 5, -3 ]);
    my $vec2 = $vec1 * 5;
    my $vec3 = Math::GSL::Vector&gt;new(10);   # 10 element zero vector
    my $vec4 = $vec1 + $vec2;
    # set the element at index 1 to -i
    # and the element at index 3 to i
    $vec3-&gt;set([ 1, -i ], [ 9, i ]);
    my @vec = $vec2-&gt;as_list;               # return elements as Perl list
    my $dot_product = $vec1 * $vec2;
    my $length      = $vec2-&gt;length;
    my $first       = $vec1-&gt;get(0);</code></pre><h2>Objected Oriented Interface to GSL Math::GSL::VectorComplex</h2> <h3><b>new()</b></h3>
<p>Creates a new Vector of the given size.</p>

<pre>    my $vector = Math::GSL::VectorComplex-&gt;new(3);
</pre>
<p>You can also create and set directly the values of the vector like this :</p>

<pre>   my $vector = Math::GSL::VectorComplex-&gt;new([2,4,1]);
</pre> <h3><b>raw()</b></h3>
<p>Get the underlying GSL vector object created by SWIG, useful for using gsl_vector_* functions which do not have an OO counterpart.</p>

<pre>    my $vector    = Math::GSL::VectorComplex-&gt;new(3);
    my $gsl_vector = $vector-&gt;raw;
    my $stuff      = gsl_vector_get($gsl_vector, 1);
</pre> <h3><b>min()</b></h3>
<p>Returns the minimum value contained in the vector.</p>

<pre>   my $vector = Math::GSL::VectorComplex-&gt;new([2,4,1]);
   my $minimum = $vector-&gt;min;
</pre> <h3><b>max()</b></h3>
<p>Returns the minimum value contained in the vector.</p>

<pre>   my $vector = Math::GSL::VectorComplex-&gt;new([2,4,1]);
   my $maximum = $vector-&gt;max;
</pre> <h3><b>length()</b></h3>
<p>Returns the number of elements contained in the vector.</p>

<pre>   my $vector = Math::GSL::VectorComplex-&gt;new([2,4,1]);
   my $length = $vector-&gt;length;
</pre> <h3><b>as_list()</b></h3>
<p>Gets the content of a Math::GSL::Vector object as a Perl list.</p>

<pre>    my $vector = Math::GSL::VectorComplex-&gt;new(3);
    ...
    my @values = $vector-&gt;as_list;
</pre> <h3><b>get()</b></h3>
<p>Gets the value of an of a Math::GSL::Vector object.</p>

<pre>    my $vector = Math::GSL::VectorComplex-&gt;new(3);
    ...
    my @values = $vector-&gt;get(2);
</pre>
<p>You can also enter an array of indices to receive their corresponding values:</p>

<pre>    my $vector = Math::GSL::VectorComplex-&gt;new(3);
    ...
    my @values = $vector-&gt;get([0,2]);
</pre> <h3><b>reverse()</b></h3>
<p>Returns the a vector with the elements in reversed order.</p>

<pre>    use Math::Complex;
    my $v1 = Math::GSL::VectorComplex-&gt;new([ 1, 2, 3*i]);
    my $v2 = $v1-&gt;reverse;
</pre> <h3><b>set()</b></h3>
<p>Sets values of an of a Math::GSL::Vector object.</p>

<pre>    my $vector = Math::GSL::VectorComplex-&gt;new(3);
    $vector-&gt;set([1,2], [8,23]);
</pre>
<p>This sets the second and third value to 8 and 23.</p> <h3><b>copy()</b></h3>
<p>Returns a copy of the vector, which has the same length and values but resides at a different location in memory.</p>

<pre>    my $vector = Math::GSL::VectorComplex-&gt;new([10 .. 20]);
    my $copy   = $vector-&gt;copy;
</pre> <h3><b>swap()</b></h3>
<p>Exchanges the values in the vectors $v with $w by copying.</p>

<pre>    my $v = Math::GSL::VectorComplex-&gt;new([1..5]);
    my $w = Math::GSL::VectorComplex-&gt;new([3..7]);
    $v-&gt;swap( $w );
</pre> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
