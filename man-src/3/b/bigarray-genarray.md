---
title: "Bigarray.Genarray(3)"
name: "bigarray-genarray"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bigarray-genarray/"
description: "Bigarray.Genarray – no description"
---

<p>Bigarray.Genarray – no description</p> <h2>Module</h2>
<p>Module Bigarray.Genarray</p> <h2>Documentation</h2>
<p>Module <b>Genarray</b> <br/> : <b>sig end</b></p>

<p><i>type</i> <b>(!'a, !'b, !'c)</b> <i>t</i></p>

<p>The type <b>Genarray.t</b> is the type of Bigarrays with variable numbers of dimensions. Any number of dimensions between 0 and 16 is supported.</p>
<p>The three type parameters to <b>Genarray.t</b> identify the array element kind and layout, as follows:</p>
<p>-the first parameter, <b>'a</b> , is the OCaml type for accessing array elements ( <b>float</b> , <b>int</b> , <b>int32</b> , <b>int64</b> , <b>nativeint</b> );</p>
<p>-the second parameter, <b>'b</b> , is the actual kind of array elements ( <b>float32_elt</b> , <b>float64_elt</b> , <b>int8_signed_elt</b> , <b>int8_unsigned_elt</b> , etc);</p>
<p>-the third parameter, <b>'c</b> , identifies the array layout ( <b>c_layout</b> or <b>fortran_layout</b> ).</p>
<p>For instance, <b>(float, float32_elt, fortran_layout) Genarray.t</b> is the type of generic Bigarrays containing 32-bit floats in Fortran layout; reads and writes in this array use the OCaml type <b>float</b> .</p>

<p><i>val create</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; int array -&gt; ('a, 'b, 'c) t</b></p>

<p><b>Genarray.create kind layout dimensions</b> returns a new Bigarray whose element kind is determined by the parameter <b>kind</b> (one of <b>float32</b> , <b>float64</b> , <b>int8_signed</b> , etc) and whose layout is determined by the parameter <b>layout</b> (one of <b>c_layout</b> or <b>fortran_layout</b> ). The <b>dimensions</b> parameter is an array of integers that indicate the size of the Bigarray in each dimension. The length of <b>dimensions</b> determines the number of dimensions of the Bigarray.</p>
<p>For instance, <b>Genarray.create int32 c_layout [|4;6;8|]</b> returns a fresh Bigarray of 32-bit integers, in C layout, having three dimensions, the three dimensions being 4, 6 and 8 respectively.</p>
<p>Bigarrays returned by <b>Genarray.create</b> are not initialized: the initial values of array elements is unspecified.</p>

<p><b>Genarray.create</b> raises <b>Invalid_argument</b> if the number of dimensions is not in the range 0 to 16 inclusive, or if one of the dimensions is negative.</p>

<p><i>val init</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt;</b> <b>int array -&gt; (int array -&gt; 'a) -&gt; ('a, 'b, 'c) t</b></p>

<p><b>Genarray.init kind layout dimensions f</b> returns a new Bigarray <b>b</b> whose element kind is determined by the parameter <b>kind</b> (one of <b>float32</b> , <b>float64</b> , <b>int8_signed</b> , etc) and whose layout is determined by the parameter <b>layout</b> (one of <b>c_layout</b> or <b>fortran_layout</b> ). The <b>dimensions</b> parameter is an array of integers that indicate the size of the Bigarray in each dimension. The length of <b>dimensions</b> determines the number of dimensions of the Bigarray.</p>
<p>Each element <b>Genarray.get b i</b> is initialized to the result of <b>f i</b> . In other words, <b>Genarray.init kind layout dimensions f</b> tabulates the results of <b>f</b> applied to the indices of a new Bigarray whose layout is described by <b>kind</b> , <b>layout</b> and <b>dimensions</b> . The index array <b>i</b> may be shared and mutated between calls to f.</p>
<p>For instance, <b>Genarray.init int c_layout [|2; 1; 3|]</b> <br/> (Array.fold_left (+) 0) returns a fresh Bigarray of integers, in C layout, having three dimensions (2, 1, 3, respectively), with the element values 0, 1, 2, 1, 2, 3.</p>

<p><b>Genarray.init</b> raises <b>Invalid_argument</b> if the number of dimensions is not in the range 0 to 16 inclusive, or if one of the dimensions is negative.</p>

<p><b>Since</b> 4.12</p>

<p><i>val num_dims</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>
<p>Return the number of dimensions of the given Bigarray.</p>

<p><i>val dims</i> : <b>('a, 'b, 'c) t -&gt; int array</b></p>

<p><b>Genarray.dims a</b> returns all dimensions of the Bigarray <b>a</b> , as an array of integers of length <b>Genarray.num_dims a</b> .</p>

<p><i>val nth_dim</i> : <b>('a, 'b, 'c) t -&gt; int -&gt; int</b></p>

<p><b>Genarray.nth_dim a n</b> returns the <b>n</b> -th dimension of the Bigarray <b>a</b> . The first dimension corresponds to <b>n = 0</b> ; the second dimension corresponds to <b>n = 1</b> ; the last dimension, to <b>n = Genarray.num_dims a - 1</b> .</p>

<p><b>Raises Invalid_argument</b> if <b>n</b> is less than 0 or greater or equal than <b>Genarray.num_dims a</b> .</p>

<p><i>val kind</i> : <b>('a, 'b, 'c) t -&gt; ('a, 'b) Bigarray.kind</b></p>
<p>Return the kind of the given Bigarray.</p>

<p><i>val layout</i> : <b>('a, 'b, 'c) t -&gt; 'c Bigarray.layout</b></p>
<p>Return the layout of the given Bigarray.</p>

<p><i>val change_layout</i> : <b>('a, 'b, 'c) t -&gt;</b> <b>'d Bigarray.layout -&gt; ('a, 'b, 'd) t</b></p>

<p><b>Genarray.change_layout a layout</b> returns a Bigarray with the specified <b>layout</b> , sharing the data with <b>a</b> (and hence having the same dimensions as <b>a</b> ). No copying of elements is involved: the new array and the original array share the same storage space. The dimensions are reversed, such that <b>get v [| a; b |]</b> in C layout becomes <b>get v [| b+1; a+1 |]</b> in Fortran layout.</p>

<p><b>Since</b> 4.04</p>

<p><i>val size_in_bytes</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>

<p><b>size_in_bytes a</b> is the number of elements in <b>a</b> multiplied by <b>a</b> 's <b>Bigarray.kind_size_in_bytes</b> .</p>

<p><b>Since</b> 4.03</p>

<p><i>val get</i> : <b>('a, 'b, 'c) t -&gt; int array -&gt; 'a</b></p>
<p>Read an element of a generic Bigarray. <b>Genarray.get a [|i1; ...; iN|]</b> returns the element of <b>a</b> whose coordinates are <b>i1</b> in the first dimension, <b>i2</b> in the second dimension, ..., <b>iN</b> in the <b>N</b> -th dimension.</p>
<p>If <b>a</b> has C layout, the coordinates must be greater or equal than 0 and strictly less than the corresponding dimensions of <b>a</b> . If <b>a</b> has Fortran layout, the coordinates must be greater or equal than 1 and less or equal than the corresponding dimensions of <b>a</b> .</p>
<p>If <b>N &gt; 3</b> , alternate syntax is provided: you can write <b>a.{i1, i2, ..., iN}</b> instead of <b>Genarray.get a [|i1; ...; iN|]</b> . (The syntax <b>a.{...}</b> with one, two or three coordinates is reserved for accessing one-, two- and three-dimensional arrays as described below.)</p>

<p><b>Raises Invalid_argument</b> if the array <b>a</b> does not have exactly <b>N</b> dimensions, or if the coordinates are outside the array bounds.</p>

<p><i>val set</i> : <b>('a, 'b, 'c) t -&gt; int array -&gt; 'a -&gt; unit</b></p>
<p>Assign an element of a generic Bigarray. <b>Genarray.set a [|i1; ...; iN|] v</b> stores the value <b>v</b> in the element of <b>a</b> whose coordinates are <b>i1</b> in the first dimension, <b>i2</b> in the second dimension, ..., <b>iN</b> in the <b>N</b> -th dimension.</p>
<p>The array <b>a</b> must have exactly <b>N</b> dimensions, and all coordinates must lie inside the array bounds, as described for <b>Genarray.get</b> ; otherwise, <b>Invalid_argument</b> is raised.</p>
<p>If <b>N &gt; 3</b> , alternate syntax is provided: you can write <b>a.{i1, i2, ..., iN} &lt;- v</b> instead of <b>Genarray.set a [|i1; ...; iN|] v</b> . (The syntax <b>a.{...} &lt;- v</b> with one, two or three coordinates is reserved for updating one-, two- and three-dimensional arrays as described below.)</p>

<p><i>val sub_left</i> : <b>('a, 'b, Bigarray.c_layout) t -&gt;</b> <b>int -&gt; int -&gt; ('a, 'b, Bigarray.c_layout) t</b></p>
<p>Extract a sub-array of the given Bigarray by restricting the first (left-most) dimension. <b>Genarray.sub_left a ofs len</b> returns a Bigarray with the same number of dimensions as <b>a</b> , and the same dimensions as <b>a</b> , except the first dimension, which corresponds to the interval <b>[ofs ... ofs + len - 1]</b> of the first dimension of <b>a</b> . No copying of elements is involved: the sub-array and the original array share the same storage space. In other terms, the element at coordinates <b>[|i1; ...; iN|]</b> of the sub-array is identical to the element at coordinates <b>[|i1+ofs; ...; iN|]</b> of the original array <b>a</b> .</p>

<p><b>Genarray.sub_left</b> applies only to Bigarrays in C layout.</p>

<p><b>Raises Invalid_argument</b> if <b>ofs</b> and <b>len</b> do not designate a valid sub-array of <b>a</b> , that is, if <b>ofs &lt; 0</b> , or <b>len &lt; 0</b> , or <b>ofs + len &gt; Genarray.nth_dim a 0</b> .</p>

<p><i>val sub_right</i> : <b>('a, 'b, Bigarray.fortran_layout) t -&gt;</b> <b>int -&gt; int -&gt; ('a, 'b, Bigarray.fortran_layout) t</b></p>
<p>Extract a sub-array of the given Bigarray by restricting the last (right-most) dimension. <b>Genarray.sub_right a ofs len</b> returns a Bigarray with the same number of dimensions as <b>a</b> , and the same dimensions as <b>a</b> , except the last dimension, which corresponds to the interval <b>[ofs ... ofs + len - 1]</b> of the last dimension of <b>a</b> . No copying of elements is involved: the sub-array and the original array share the same storage space. In other terms, the element at coordinates <b>[|i1; ...; iN|]</b> of the sub-array is identical to the element at coordinates <b>[|i1; ...; iN+ofs|]</b> of the original array <b>a</b> .</p>

<p><b>Genarray.sub_right</b> applies only to Bigarrays in Fortran layout.</p>

<p><b>Raises Invalid_argument</b> if <b>ofs</b> and <b>len</b> do not designate a valid sub-array of <b>a</b> , that is, if <b>ofs &lt; 1</b> , or <b>len &lt; 0</b> , or <b>ofs + len &gt; Genarray.nth_dim a (Genarray.num_dims a - 1)</b> .</p>

<p><i>val slice_left</i> : <b>('a, 'b, Bigarray.c_layout) t -&gt;</b> <b>int array -&gt; ('a, 'b, Bigarray.c_layout) t</b></p>
<p>Extract a sub-array of lower dimension from the given Bigarray by fixing one or several of the first (left-most) coordinates. <b>Genarray.slice_left a [|i1; ... ; iM|]</b> returns the 'slice' of <b>a</b> obtained by setting the first <b>M</b> coordinates to <b>i1</b> , ..., <b>iM</b> . If <b>a</b> has <b>N</b> dimensions, the slice has dimension <b>N - M</b> , and the element at coordinates <b>[|j1; ...; j(N-M)|]</b> in the slice is identical to the element at coordinates <b>[|i1; ...; iM; j1; ...; j(N-M)|]</b> in the original array <b>a</b> . No copying of elements is involved: the slice and the original array share the same storage space.</p>

<p><b>Genarray.slice_left</b> applies only to Bigarrays in C layout.</p>

<p><b>Raises Invalid_argument</b> if <b>M &gt;= N</b> , or if <b>[|i1; ... ; iM|]</b> is outside the bounds of <b>a</b> .</p>

<p><i>val slice_right</i> : <b>('a, 'b, Bigarray.fortran_layout) t -&gt;</b> <b>int array -&gt; ('a, 'b, Bigarray.fortran_layout) t</b></p>
<p>Extract a sub-array of lower dimension from the given Bigarray by fixing one or several of the last (right-most) coordinates. <b>Genarray.slice_right a [|i1; ... ; iM|]</b> returns the 'slice' of <b>a</b> obtained by setting the last <b>M</b> coordinates to <b>i1</b> , ..., <b>iM</b> . If <b>a</b> has <b>N</b> dimensions, the slice has dimension <b>N - M</b> , and the element at coordinates <b>[|j1; ...; j(N-M)|]</b> in the slice is identical to the element at coordinates <b>[|j1; ...; j(N-M); i1; ...; iM|]</b> in the original array <b>a</b> . No copying of elements is involved: the slice and the original array share the same storage space.</p>

<p><b>Genarray.slice_right</b> applies only to Bigarrays in Fortran layout.</p>

<p><b>Raises Invalid_argument</b> if <b>M &gt;= N</b> , or if <b>[|i1; ... ; iM|]</b> is outside the bounds of <b>a</b> .</p>

<p><i>val blit</i> : <b>('a, 'b, 'c) t -&gt; ('a, 'b, 'c) t -&gt; unit</b></p>
<p>Copy all elements of a Bigarray in another Bigarray. <b>Genarray.blit src dst</b> copies all elements of <b>src</b> into <b>dst</b> . Both arrays <b>src</b> and <b>dst</b> must have the same number of dimensions and equal dimensions. Copying a sub-array of <b>src</b> to a sub-array of <b>dst</b> can be achieved by applying <b>Genarray.blit</b> to sub-array or slices of <b>src</b> and <b>dst</b> .</p>

<p><i>val fill</i> : <b>('a, 'b, 'c) t -&gt; 'a -&gt; unit</b></p>
<p>Set all elements of a Bigarray to a given value. <b>Genarray.fill a v</b> stores the value <b>v</b> in all elements of the Bigarray <b>a</b> . Setting only some elements of <b>a</b> to <b>v</b> can be achieved by applying <b>Genarray.fill</b> to a sub-array or a slice of <b>a</b> .</p>
