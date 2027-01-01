---
title: "Bigarray.Array1(3)"
name: "bigarray-array1"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bigarray-array1/"
description: "Bigarray.Array1 – One-dimensional arrays."
---

<p>Bigarray.Array1 – One-dimensional arrays.</p> <h2>Module</h2>
<p>Module Bigarray.Array1</p> <h2>Documentation</h2>
<p>Module <b>Array1</b> <br/> : <b>sig end</b></p>

<p>One-dimensional arrays. The <b>Array1</b> structure provides operations similar to those of <b>Bigarray.Genarray</b> , but specialized to the case of one-dimensional arrays. (The <b>Bigarray.Array2</b> and <b>Bigarray.Array3</b> structures below provide operations specialized for two- and three-dimensional arrays.) Statically knowing the number of dimensions of the array allows faster operations, and more precise static type-checking.</p>

<p><i>type</i> <b>(!'a, !'b, !'c)</b> <i>t</i></p>

<p>The type of one-dimensional Bigarrays whose elements have OCaml type <b>'a</b> , representation kind <b>'b</b> , and memory layout <b>'c</b> .</p>

<p><i>val create</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; int -&gt; ('a, 'b, 'c) t</b></p>

<p><b>Array1.create kind layout dim</b> returns a new Bigarray of one dimension, whose size is <b>dim</b> . <b>kind</b> and <b>layout</b> determine the array element kind and the array layout as described for <b>Bigarray.Genarray.create</b> .</p>

<p><i>val init</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; int -&gt; (int -&gt; 'a) -&gt; ('a, 'b, 'c) t</b></p>

<p><b>Array1.init kind layout dim f</b> returns a new Bigarray <b>b</b> of one dimension, whose size is <b>dim</b> . <b>kind</b> and <b>layout</b> determine the array element kind and the array layout as described for <b>Bigarray.Genarray.create</b> .</p>
<p>Each element <b>Array1.get b i</b> of the array is initialized to the result of <b>f i</b> .</p>
<p>In other words, <b>Array1.init kind layout dimensions f</b> tabulates the results of <b>f</b> applied to the indices of a new Bigarray whose layout is described by <b>kind</b> , <b>layout</b> and <b>dim</b> .</p>

<p><b>Since</b> 4.12</p>

<p><i>val dim</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>
<p>Return the size (dimension) of the given one-dimensional Bigarray.</p>

<p><i>val kind</i> : <b>('a, 'b, 'c) t -&gt; ('a, 'b) Bigarray.kind</b></p>
<p>Return the kind of the given Bigarray.</p>

<p><i>val layout</i> : <b>('a, 'b, 'c) t -&gt; 'c Bigarray.layout</b></p>
<p>Return the layout of the given Bigarray.</p>

<p><i>val change_layout</i> : <b>('a, 'b, 'c) t -&gt;</b> <b>'d Bigarray.layout -&gt; ('a, 'b, 'd) t</b></p>

<p><b>Array1.change_layout a layout</b> returns a Bigarray with the specified <b>layout</b> , sharing the data with <b>a</b> (and hence having the same dimension as <b>a</b> ). No copying of elements is involved: the new array and the original array share the same storage space.</p>

<p><b>Since</b> 4.06</p>

<p><i>val size_in_bytes</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>

<p><b>size_in_bytes a</b> is the number of elements in <b>a</b> multiplied by <b>a</b> 's <b>Bigarray.kind_size_in_bytes</b> .</p>

<p><b>Since</b> 4.03</p>

<p><i>val get</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; 'a</b></p>

<p><b>Array1.get a x</b> , or alternatively <b>a.{x}</b> , returns the element of <b>a</b> at index <b>x</b> . <b>x</b> must be greater or equal than <b>0</b> and strictly less than <b>Array1.dim a</b> if <b>a</b> has C layout. If <b>a</b> has Fortran layout, <b>x</b> must be greater or equal than <b>1</b> and less or equal than <b>Array1.dim a</b> . Otherwise, <b>Invalid_argument</b> is raised.</p>

<p><i>val set</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; 'a -&gt; unit</b></p>

<p><b>Array1.set a x v</b> , also written <b>a.{x} &lt;- v</b> , stores the value <b>v</b> at index <b>x</b> in <b>a</b> . <b>x</b> must be inside the bounds of <b>a</b> as described in <b>Bigarray.Array1.get</b> ; otherwise, <b>Invalid_argument</b> is raised.</p>

<p><i>val sub</i> : <b>('a, 'b, 'c) t -&gt;</b> <b>int -&gt; int -&gt; ('a, 'b, 'c) t</b></p>
<p>Extract a sub-array of the given one-dimensional Bigarray. See <b>Bigarray.Genarray.sub_left</b> for more details.</p>

<p><i>val slice</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; ('a, 'b, 'c) Bigarray.Array0.t</b></p>
<p>Extract a scalar (zero-dimensional slice) of the given one-dimensional Bigarray. The integer parameter is the index of the scalar to extract. See <b>Bigarray.Genarray.slice_left</b> and <b>Bigarray.Genarray.slice_right</b> for more details.</p>

<p><b>Since</b> 4.05</p>

<p><i>val blit</i> : <b>('a, 'b, 'c) t -&gt; ('a, 'b, 'c) t -&gt; unit</b></p>
<p>Copy the first Bigarray to the second Bigarray. See <b>Bigarray.Genarray.blit</b> for more details.</p>

<p><i>val fill</i> : <b>('a, 'b, 'c) t -&gt; 'a -&gt; unit</b></p>
<p>Fill the given Bigarray with the given value. See <b>Bigarray.Genarray.fill</b> for more details.</p>

<p><i>val of_array</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; 'a array -&gt; ('a, 'b, 'c) t</b></p>
<p>Build a one-dimensional Bigarray initialized from the given array.</p>

<p><i>val unsafe_get</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; 'a</b></p>
<p>Like <b>Bigarray.Array1.get</b> , but bounds checking is not always performed. Use with caution and only when the program logic guarantees that the access is within bounds.</p>

<p><i>val unsafe_set</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; 'a -&gt; unit</b></p>
<p>Like <b>Bigarray.Array1.set</b> , but bounds checking is not always performed. Use with caution and only when the program logic guarantees that the access is within bounds.</p>
