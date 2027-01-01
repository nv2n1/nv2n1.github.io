---
title: "std::gslice(3)"
name: "std-gslice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-gslice/"
description: "std::gslice – Class defining multi-dimensional subset of an array."
---

<p>std::gslice – Class defining multi-dimensional subset of an array.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gslice.h&gt;</code></pre><h3>Public Member Functions</h3><p>gslice () Construct an empty slice. gslice (const gslice &amp;) Copy constructor. gslice (size_t __o, const valarray&lt; size_t &gt; &amp;__l, const valarray&lt; size_t &gt; &amp;__s) Construct a slice. ~gslice () Destructor. gslice &amp; operator= (const gslice &amp;) Assignment operator. valarray&lt; size_t &gt; size () const Return array of sizes of slice dimensions. size_t start () const Return array offset of first slice element. valarray&lt; size_t &gt; stride () const Return array of array strides for each dimension.</p><h3>Friends</h3><p>template&lt;typename _Tp&gt; class valarray</p><h2>Detailed Description</h2>
<p>Class defining multi-dimensional subset of an array.</p>
<p>The slice class represents a multi-dimensional subset of an array, specified by three parameter sets: start offset, size array, and stride array. The start offset is the index of the first element of the array that is part of the subset. The size and stride array describe each dimension of the slice. Size is the number of elements in that dimension, and stride is the distance in the array between successive elements in that dimension. Each dimension's size and stride is taken to begin at an array element described by the previous dimension. The size array and stride array must be the same size.</p>

<p>For example, if you have offset==3, stride[0]==11, size[1]==3, stride[1]==3, then slice[0,0]==array[3], slice[0,1]==array[6], slice[0,2]==array[9], slice[1,0]==array[14], slice[1,1]==array[17], slice[1,2]==array[20].</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
