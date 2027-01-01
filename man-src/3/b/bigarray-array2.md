---
title: "Bigarray.Array2(3)"
name: "bigarray-array2"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bigarray-array2/"
description: "Bigarray.Array2 – Two-dimensional arrays."
---

<p>Bigarray.Array2 – Two-dimensional arrays.</p> <h2>Module</h2>
<p>Module Bigarray.Array2</p> <h2>Documentation</h2>
<p>Module <b>Array2</b> <br/> : <b>sig end</b></p>

<p>Two-dimensional arrays. The <b>Array2</b> structure provides operations similar to those of <b>Bigarray.Genarray</b> , but specialized to the case of two-dimensional arrays.</p>

<p><i>type</i> <b>(!'a, !'b, !'c)</b> <i>t</i></p>

<p>The type of two-dimensional Bigarrays whose elements have OCaml type <b>'a</b> , representation kind <b>'b</b> , and memory layout <b>'c</b> .</p>

<p><i>val create</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; int -&gt; int -&gt; ('a, 'b, 'c) t</b></p>

<p><b>Array2.create kind layout dim1 dim2</b> returns a new Bigarray of two dimensions, whose size is <b>dim1</b> in the first dimension and <b>dim2</b> in the second dimension. <b>kind</b> and <b>layout</b> determine the array element kind and the array layout as described for <b>Bigarray.Genarray.create</b> .</p>

<p><i>val init</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt;</b> <b>int -&gt; int -&gt; (int -&gt; int -&gt; 'a) -&gt; ('a, 'b, 'c) t</b></p>

<p><b>Array2.init kind layout dim1 dim2 f</b> returns a new Bigarray <b>b</b> of two dimensions, whose size is <b>dim2</b> in the first dimension and <b>dim2</b> in the second dimension. <b>kind</b> and <b>layout</b> determine the array element kind and the array layout as described for <b>Bigarray.Genarray.create</b> .</p>
<p>Each element <b>Array2.get b i j</b> of the array is initialized to the result of <b>f i j</b> .</p>
<p>In other words, <b>Array2.init kind layout dim1 dim2 f</b> tabulates the results of <b>f</b> applied to the indices of a new Bigarray whose layout is described by <b>kind</b> , <b>layout</b> , <b>dim1</b> and <b>dim2</b> .</p>

<p><b>Since</b> 4.12</p>

<p><i>val dim1</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>
<p>Return the first dimension of the given two-dimensional Bigarray.</p>

<p><i>val dim2</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>
<p>Return the second dimension of the given two-dimensional Bigarray.</p>

<p><i>val kind</i> : <b>('a, 'b, 'c) t -&gt; ('a, 'b) Bigarray.kind</b></p>
<p>Return the kind of the given Bigarray.</p>

<p><i>val layout</i> : <b>('a, 'b, 'c) t -&gt; 'c Bigarray.layout</b></p>
<p>Return the layout of the given Bigarray.</p>

<p><i>val change_layout</i> : <b>('a, 'b, 'c) t -&gt;</b> <b>'d Bigarray.layout -&gt; ('a, 'b, 'd) t</b></p>

<p><b>Array2.change_layout a layout</b> returns a Bigarray with the specified <b>layout</b> , sharing the data with <b>a</b> (and hence having the same dimensions as <b>a</b> ). No copying of elements is involved: the new array and the original array share the same storage space. The dimensions are reversed, such that <b>get v [| a; b |]</b> in C layout becomes <b>get v [| b+1; a+1 |]</b> in Fortran layout.</p>

<p><b>Since</b> 4.06</p>

<p><i>val size_in_bytes</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>

<p><b>size_in_bytes a</b> is the number of elements in <b>a</b> multiplied by <b>a</b> 's <b>Bigarray.kind_size_in_bytes</b> .</p>

<p><b>Since</b> 4.03</p>

<p><i>val get</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; int -&gt; 'a</b></p>

<p><b>Array2.get a x y</b> , also written <b>a.{x,y}</b> , returns the element of <b>a</b> at coordinates ( <b>x</b> , <b>y</b> ). <b>x</b> and <b>y</b> must be within the bounds of <b>a</b> , as described for <b>Bigarray.Genarray.get</b> ; otherwise, <b>Invalid_argument</b> is raised.</p>

<p><i>val set</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; int -&gt; 'a -&gt; unit</b></p>

<p><b>Array2.set a x y v</b> , or alternatively <b>a.{x,y} &lt;- v</b> , stores the value <b>v</b> at coordinates ( <b>x</b> , <b>y</b> ) in <b>a</b> . <b>x</b> and <b>y</b> must be within the bounds of <b>a</b> , as described for <b>Bigarray.Genarray.set</b> ; otherwise, <b>Invalid_argument</b> is raised.</p>

<p><i>val sub_left</i> : <b>('a, 'b, Bigarray.c_layout) t -&gt;</b> <b>int -&gt; int -&gt; ('a, 'b, Bigarray.c_layout) t</b></p>
<p>Extract a two-dimensional sub-array of the given two-dimensional Bigarray by restricting the first dimension. See <b>Bigarray.Genarray.sub_left</b> for more details. <b>Array2.sub_left</b> applies only to arrays with C layout.</p>

<p><i>val sub_right</i> : <b>('a, 'b, Bigarray.fortran_layout) t -&gt;</b> <b>int -&gt; int -&gt; ('a, 'b, Bigarray.fortran_layout) t</b></p>
<p>Extract a two-dimensional sub-array of the given two-dimensional Bigarray by restricting the second dimension. See <b>Bigarray.Genarray.sub_right</b> for more details. <b>Array2.sub_right</b> applies only to arrays with Fortran layout.</p>

<p><i>val slice_left</i> : <b>('a, 'b, Bigarray.c_layout) t -&gt;</b> <b>int -&gt; ('a, 'b, Bigarray.c_layout) Bigarray.Array1.t</b></p>
<p>Extract a row (one-dimensional slice) of the given two-dimensional Bigarray. The integer parameter is the index of the row to extract. See <b>Bigarray.Genarray.slice_left</b> for more details. <b>Array2.slice_left</b> applies only to arrays with C layout.</p>

<p><i>val slice_right</i> : <b>('a, 'b, Bigarray.fortran_layout) t -&gt;</b> <b>int -&gt; ('a, 'b, Bigarray.fortran_layout) Bigarray.Array1.t</b></p>
<p>Extract a column (one-dimensional slice) of the given two-dimensional Bigarray. The integer parameter is the index of the column to extract. See <b>Bigarray.Genarray.slice_right</b> for more details. <b>Array2.slice_right</b> applies only to arrays with Fortran layout.</p>

<p><i>val blit</i> : <b>('a, 'b, 'c) t -&gt; ('a, 'b, 'c) t -&gt; unit</b></p>
<p>Copy the first Bigarray to the second Bigarray. See <b>Bigarray.Genarray.blit</b> for more details.</p>

<p><i>val fill</i> : <b>('a, 'b, 'c) t -&gt; 'a -&gt; unit</b></p>
<p>Fill the given Bigarray with the given value. See <b>Bigarray.Genarray.fill</b> for more details.</p>

<p><i>val of_array</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; 'a array array -&gt; ('a, 'b, 'c) t</b></p>
<p>Build a two-dimensional Bigarray initialized from the given array of arrays.</p>

<p><i>val unsafe_get</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; int -&gt; 'a</b></p>
<p>Like <b>Bigarray.Array2.get</b> , but bounds checking is not always performed.</p>

<p><i>val unsafe_set</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; int -&gt; 'a -&gt; unit</b></p>
<p>Like <b>Bigarray.Array2.set</b> , but bounds checking is not always performed.</p>
