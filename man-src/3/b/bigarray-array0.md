---
title: "Bigarray.Array0(3)"
name: "bigarray-array0"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bigarray-array0/"
description: "Bigarray.Array0 – Zero-dimensional arrays."
---

<p>Bigarray.Array0 – Zero-dimensional arrays.</p> <h2>Module</h2>
<p>Module Bigarray.Array0</p> <h2>Documentation</h2>
<p>Module <b>Array0</b> <br/> : <b>sig end</b></p>

<p>Zero-dimensional arrays. The <b>Array0</b> structure provides operations similar to those of <b>Bigarray.Genarray</b> , but specialized to the case of zero-dimensional arrays that only contain a single scalar value. Statically knowing the number of dimensions of the array allows faster operations, and more precise static type-checking.</p>

<p><b>Since</b> 4.05</p>

<p><i>type</i> <b>(!'a, !'b, !'c)</b> <i>t</i></p>

<p>The type of zero-dimensional Bigarrays whose elements have OCaml type <b>'a</b> , representation kind <b>'b</b> , and memory layout <b>'c</b> .</p>

<p><i>val create</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; ('a, 'b, 'c) t</b></p>

<p><b>Array0.create kind layout</b> returns a new Bigarray of zero dimension. <b>kind</b> and <b>layout</b> determine the array element kind and the array layout as described for <b>Bigarray.Genarray.create</b> .</p>

<p><i>val init</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; 'a -&gt; ('a, 'b, 'c) t</b></p>

<p><b>Array0.init kind layout v</b> behaves like <b>Array0.create kind layout</b> except that the element is additionally initialized to the value <b>v</b> .</p>

<p><b>Since</b> 4.12</p>

<p><i>val kind</i> : <b>('a, 'b, 'c) t -&gt; ('a, 'b) Bigarray.kind</b></p>
<p>Return the kind of the given Bigarray.</p>

<p><i>val layout</i> : <b>('a, 'b, 'c) t -&gt; 'c Bigarray.layout</b></p>
<p>Return the layout of the given Bigarray.</p>

<p><i>val change_layout</i> : <b>('a, 'b, 'c) t -&gt;</b> <b>'d Bigarray.layout -&gt; ('a, 'b, 'd) t</b></p>

<p><b>Array0.change_layout a layout</b> returns a Bigarray with the specified <b>layout</b> , sharing the data with <b>a</b> . No copying of elements is involved: the new array and the original array share the same storage space.</p>

<p><b>Since</b> 4.06</p>

<p><i>val size_in_bytes</i> : <b>('a, 'b, 'c) t -&gt; int</b></p>

<p><b>size_in_bytes a</b> is <b>a</b> 's <b>Bigarray.kind_size_in_bytes</b> .</p>

<p><i>val get</i> : <b>('a, 'b, 'c) t -&gt; 'a</b></p>

<p><b>Array0.get a</b> returns the only element in <b>a</b> .</p>

<p><i>val set</i> : <b>('a, 'b, 'c) t -&gt; 'a -&gt; unit</b></p>

<p><b>Array0.set a x v</b> stores the value <b>v</b> in <b>a</b> .</p>

<p><i>val blit</i> : <b>('a, 'b, 'c) t -&gt; ('a, 'b, 'c) t -&gt; unit</b></p>
<p>Copy the first Bigarray to the second Bigarray. See <b>Bigarray.Genarray.blit</b> for more details.</p>

<p><i>val fill</i> : <b>('a, 'b, 'c) t -&gt; 'a -&gt; unit</b></p>
<p>Fill the given Bigarray with the given value. See <b>Bigarray.Genarray.fill</b> for more details.</p>

<p><i>val of_value</i> : <b>('a, 'b) Bigarray.kind -&gt;</b> <b>'c Bigarray.layout -&gt; 'a -&gt; ('a, 'b, 'c) t</b></p>
<p>Build a zero-dimensional Bigarray initialized from the given value.</p>
