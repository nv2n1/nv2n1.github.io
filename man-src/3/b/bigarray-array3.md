---
title: "Bigarray.Array3(3)"
name: "bigarray-array3"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bigarray-array3/"
description: "Bigarray.Array3 – Three-dimensional arrays."
---

<p>Bigarray.Array3 – Three-dimensional arrays.</p> <h2>Module</h2>
<p>Module Bigarray.Array3</p> <h2>Documentation</h2>
<p>Module <b>Array3</b> <br/> : <b>sig end</b></p>

<p>Three-dimensional arrays. The <b>Array3</b> structure provides operations similar to those of <b>Bigarray.Genarray</b> , but specialized to the case of three-dimensional arrays.</p>

<p><i>type</i> <b>(!'a, !'b, !'c)</b> <i>t</i></p>

<p>The type of three-dimensional Bigarrays whose elements have OCaml type <b>'a</b> , representation kind <b>'b</b> , and memory layout <b>'c</b> .</p>

<p><i>val create</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; int -&gt; int -&gt; int -&gt; ('a, 'b, 'c) t</b></p>

<p><b>Array3.create kind layout dim1 dim2 dim3</b> returns a new Bigarray of three dimensions, whose size is <b>dim1</b> in the first dimension, <b>dim2</b> in the second dimension, and <b>dim3</b> in the third. <b>kind</b> and <b>layout</b> determine the array element kind and the array layout as described for <b>Bigarray.Genarray.create</b> .</p>

<p><i>val init</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt;</b> <b>int -&gt;</b> <b>int -&gt; int -&gt; (int -&gt; int -&gt; int -&gt; 'a) -&gt; ('a, 'b, 'c) t</b></p>

<p><b>Array3.init kind layout dim1 dim2 dim3 f</b> returns a new Bigarray <b>b</b> of three dimensions, whose size is <b>dim1</b> in the first dimension, <b>dim2</b> in the second dimension, and <b>dim3</b> in the third. <b>kind</b> and <b>layout</b> determine the array element kind and the array layout as described for <b>Bigarray.Genarray.create</b> .</p>
<p>Each element <b>Array3.get b i j k</b> of the array is initialized to the result of <b>f i j k</b> .</p>
<p>In other words, <b>Array3.init kind layout dim1 dim2 dim3 f</b> tabulates the results of <b>f</b> applied to the indices of a new Bigarray whose layout is described by <b>kind</b> , <b>layout</b> , <b>dim1</b> , <b>dim2</b> and <b>dim3</b> .</p>

<p><b>Since</b> 4.12</p>

<p><i>val dim1</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>
<p>Return the first dimension of the given three-dimensional Bigarray.</p>

<p><i>val dim2</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>
<p>Return the second dimension of the given three-dimensional Bigarray.</p>

<p><i>val dim3</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>
<p>Return the third dimension of the given three-dimensional Bigarray.</p>

<p><i>val kind</i> : <b>('a, 'b, 'c) t -&gt; ('a, 'b) Bigarray.kind</b></p>
<p>Return the kind of the given Bigarray.</p>

<p><i>val layout</i> : <b>('a, 'b, 'c) t -&gt; 'c Bigarray.layout</b></p>
<p>Return the layout of the given Bigarray.</p>

<p><i>val change_layout</i> : <b>('a, 'b, 'c) t -&gt;</b> <b>'d Bigarray.layout -&gt; ('a, 'b, 'd) t</b></p>

<p><b>Array3.change_layout a layout</b> returns a Bigarray with the specified <b>layout</b> , sharing the data with <b>a</b> (and hence having the same dimensions as <b>a</b> ). No copying of elements is involved: the new array and the original array share the same storage space. The dimensions are reversed, such that <b>get v [| a; b; c |]</b> in C layout becomes <b>get v [| c+1; b+1; a+1 |]</b> in Fortran layout.</p>

<p><b>Since</b> 4.06</p>

<p><i>val size_in_bytes</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>

<p><b>size_in_bytes a</b> is the number of elements in <b>a</b> multiplied by <b>a</b> 's <b>Bigarray.kind_size_in_bytes</b> .</p>

<p><b>Since</b> 4.03</p>

<p><i>val get</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; int -&gt; int -&gt; 'a</b></p>

<p><b>Array3.get a x y z</b> , also written <b>a.{x,y,z}</b> , returns the element of <b>a</b> at coordinates ( <b>x</b> , <b>y</b> , <b>z</b> ). <b>x</b> , <b>y</b> and <b>z</b> must be within the bounds of <b>a</b> , as described for <b>Bigarray.Genarray.get</b> ; otherwise, <b>Invalid_argument</b> is raised.</p>

<p><i>val set</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; int -&gt; int -&gt; 'a -&gt; unit</b></p>

<p><b>Array3.set a x y v</b> , or alternatively <b>a.{x,y,z} &lt;- v</b> , stores the value <b>v</b> at coordinates ( <b>x</b> , <b>y</b> , <b>z</b> ) in <b>a</b> . <b>x</b> , <b>y</b> and <b>z</b> must be within the bounds of <b>a</b> , as described for <b>Bigarray.Genarray.set</b> ; otherwise, <b>Invalid_argument</b> is raised.</p>

<p><i>val sub_left</i> : <b>('a, 'b, Bigarray.c_layout) t -&gt;</b> <b>int -&gt; int -&gt; ('a, 'b, Bigarray.c_layout) t</b></p>
<p>Extract a three-dimensional sub-array of the given three-dimensional Bigarray by restricting the first dimension. See <b>Bigarray.Genarray.sub_left</b> for more details. <b>Array3.sub_left</b> applies only to arrays with C layout.</p>

<p><i>val sub_right</i> : <b>('a, 'b, Bigarray.fortran_layout) t -&gt;</b> <b>int -&gt; int -&gt; ('a, 'b, Bigarray.fortran_layout) t</b></p>
<p>Extract a three-dimensional sub-array of the given three-dimensional Bigarray by restricting the second dimension. See <b>Bigarray.Genarray.sub_right</b> for more details. <b>Array3.sub_right</b> applies only to arrays with Fortran layout.</p>

<p><i>val slice_left_1</i> : <b>('a, 'b, Bigarray.c_layout) t -&gt;</b> <b>int -&gt; int -&gt; ('a, 'b, Bigarray.c_layout) Bigarray.Array1.t</b></p>
<p>Extract a one-dimensional slice of the given three-dimensional Bigarray by fixing the first two coordinates. The integer parameters are the coordinates of the slice to extract. See <b>Bigarray.Genarray.slice_left</b> for more details. <b>Array3.slice_left_1</b> applies only to arrays with C layout.</p>

<p><i>val slice_right_1</i> : <b>('a, 'b, Bigarray.fortran_layout) t -&gt;</b> <b>int -&gt; int -&gt; ('a, 'b, Bigarray.fortran_layout) Bigarray.Array1.t</b></p>
<p>Extract a one-dimensional slice of the given three-dimensional Bigarray by fixing the last two coordinates. The integer parameters are the coordinates of the slice to extract. See <b>Bigarray.Genarray.slice_right</b> for more details. <b>Array3.slice_right_1</b> applies only to arrays with Fortran layout.</p>

<p><i>val slice_left_2</i> : <b>('a, 'b, Bigarray.c_layout) t -&gt;</b> <b>int -&gt; ('a, 'b, Bigarray.c_layout) Bigarray.Array2.t</b></p>
<p>Extract a two-dimensional slice of the given three-dimensional Bigarray by fixing the first coordinate. The integer parameter is the first coordinate of the slice to extract. See <b>Bigarray.Genarray.slice_left</b> for more details. <b>Array3.slice_left_2</b> applies only to arrays with C layout.</p>

<p><i>val slice_right_2</i> : <b>('a, 'b, Bigarray.fortran_layout) t -&gt;</b> <b>int -&gt; ('a, 'b, Bigarray.fortran_layout) Bigarray.Array2.t</b></p>
<p>Extract a two-dimensional slice of the given three-dimensional Bigarray by fixing the last coordinate. The integer parameter is the coordinate of the slice to extract. See <b>Bigarray.Genarray.slice_right</b> for more details. <b>Array3.slice_right_2</b> applies only to arrays with Fortran layout.</p>

<p><i>val blit</i> : <b>('a, 'b, 'c) t -&gt; ('a, 'b, 'c) t -&gt; unit</b></p>
<p>Copy the first Bigarray to the second Bigarray. See <b>Bigarray.Genarray.blit</b> for more details.</p>

<p><i>val fill</i> : <b>('a, 'b, 'c) t -&gt; 'a -&gt; unit</b></p>
<p>Fill the given Bigarray with the given value. See <b>Bigarray.Genarray.fill</b> for more details.</p>

<p><i>val of_array</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; 'a array array array -&gt; ('a, 'b, 'c) t</b></p>
<p>Build a three-dimensional Bigarray initialized from the given array of arrays of arrays.</p>

<p><i>val unsafe_get</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; int -&gt; int -&gt; 'a</b></p>
<p>Like <b>Bigarray.Array3.get</b> , but bounds checking is not always performed.</p>

<p><i>val unsafe_set</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; int -&gt; int -&gt; 'a -&gt; unit</b></p>
<p>Like <b>Bigarray.Array3.set</b> , but bounds checking is not always performed.</p>
