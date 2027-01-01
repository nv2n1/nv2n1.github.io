---
title: "Bigarray(3)"
name: "bigarray"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bigarray/"
description: "Bigarray – Large, multi-dimensional, numerical arrays."
---

<p>Bigarray – Large, multi-dimensional, numerical arrays.</p> <h2>Module</h2>
<p>Module Bigarray</p> <h2>Documentation</h2>
<p>Module <b>Bigarray</b> <br/> : <b>sig end</b></p>

<p>Large, multi-dimensional, numerical arrays.</p>
<p>This module implements multi-dimensional arrays of integers and floating-point numbers, thereafter referred to as 'Bigarrays', to distinguish them from the standard OCaml arrays described in <b>Array</b> .</p>
<p>The implementation allows efficient sharing of large numerical arrays between OCaml code and C or Fortran numerical libraries.</p>
<p>The main differences between 'Bigarrays' and standard OCaml arrays are as follows:</p>
<p>-Bigarrays are not limited in size, unlike OCaml arrays. (Normal float arrays are limited to 2,097,151 elements on a 32-bit platform, and normal arrays of other types to 4,194,303 elements.)</p>
<p>-Bigarrays are multi-dimensional. Any number of dimensions between 0 and 16 is supported. In contrast, OCaml arrays are mono-dimensional and require encoding multi-dimensional arrays as arrays of arrays.</p>
<p>-Bigarrays can only contain integers and floating-point numbers, while OCaml arrays can contain arbitrary OCaml data types.</p>
<p>-Bigarrays provide more space-efficient storage of integer and floating-point elements than normal OCaml arrays, in particular because they support 'small' types such as single-precision floats and 8 and 16-bit integers, in addition to the standard OCaml types of double-precision floats and 32 and 64-bit integers.</p>
<p>-The memory layout of Bigarrays is entirely compatible with that of arrays in C and Fortran, allowing large arrays to be passed back and forth between OCaml code and C / Fortran code with no data copying at all.</p>
<p>-Bigarrays support interesting high-level operations that normal arrays do not provide efficiently, such as extracting sub-arrays and 'slicing' a multi-dimensional array along certain dimensions, all without any copying.</p>
<p>Users of this module are encouraged to do <b>open Bigarray</b> in their source, then refer to array types and operations via short dot notation, e.g. <b>Array1.t</b> or <b>Array2.sub</b> .</p>
<p>Bigarrays support all the OCaml ad-hoc polymorphic operations:</p>
<p>-comparisons ( <b>=</b> , <b>&lt;&gt;</b> , <b>&lt;=</b> , etc, as well as <b>compare</b> );</p>
<p>-hashing (module <b>Hash</b> );</p>
<p>-and structured input-output (the functions from the <b>Marshal</b> module, as well as <b>output_value</b> and <b>input_value</b> ).</p>

 <h3>Element kinds</h3>
<p>Bigarrays can contain elements of the following kinds:</p>
<p>-IEEE half precision (16 bits) floating-point numbers ( <b>Bigarray.float16_elt</b> ),</p>
<p>-IEEE single precision (32 bits) floating-point numbers ( <b>Bigarray.float32_elt</b> ),</p>
<p>-IEEE double precision (64 bits) floating-point numbers ( <b>Bigarray.float64_elt</b> ),</p>
<p>-IEEE single precision (2 * 32 bits) floating-point complex numbers ( <b>Bigarray.complex32_elt</b> ),</p>
<p>-IEEE double precision (2 * 64 bits) floating-point complex numbers ( <b>Bigarray.complex64_elt</b> ),</p>
<p>-8-bit integers (signed or unsigned) ( <b>Bigarray.int8_signed_elt</b> or <b>Bigarray.int8_unsigned_elt</b> ),</p>
<p>-16-bit integers (signed or unsigned) ( <b>Bigarray.int16_signed_elt</b> or <b>Bigarray.int16_unsigned_elt</b> ),</p>
<p>-OCaml integers (signed, 31 bits on 32-bit architectures, 63 bits on 64-bit architectures) ( <b>Bigarray.int_elt</b> ),</p>
<p>-32-bit signed integers ( <b>Bigarray.int32_elt</b> ),</p>
<p>-64-bit signed integers ( <b>Bigarray.int64_elt</b> ),</p>
<p>-platform-native signed integers (32 bits on 32-bit architectures, 64 bits on 64-bit architectures) ( <b>Bigarray.nativeint_elt</b> ).</p>
<p>Each element kind is represented at the type level by one of the <b>*_elt</b> types defined below (defined with a single constructor instead of abstract types for technical injectivity reasons).</p>
<p><i>type float16_elt</i> = <br/> | Float16_elt</p>

<p><i>type float32_elt</i> = <br/> | Float32_elt</p>

<p><i>type float64_elt</i> = <br/> | Float64_elt</p>

<p><i>type int8_signed_elt</i> = <br/> | Int8_signed_elt</p>

<p><i>type int8_unsigned_elt</i> = <br/> | Int8_unsigned_elt</p>

<p><i>type int16_signed_elt</i> = <br/> | Int16_signed_elt</p>

<p><i>type int16_unsigned_elt</i> = <br/> | Int16_unsigned_elt</p>

<p><i>type int32_elt</i> = <br/> | Int32_elt</p>

<p><i>type int64_elt</i> = <br/> | Int64_elt</p>

<p><i>type int_elt</i> = <br/> | Int_elt</p>

<p><i>type nativeint_elt</i> = <br/> | Nativeint_elt</p>

<p><i>type complex32_elt</i> = <br/> | Complex32_elt</p>

<p><i>type complex64_elt</i> = <br/> | Complex64_elt</p>

<p><i>type</i> <b>('a, 'b)</b> <i>kind</i> = <br/> | Float32 <b>:</b> <b>(float, float32_elt) kind</b> <br/> | Float64 <b>:</b> <b>(float, float64_elt) kind</b> <br/> | Int8_signed <b>:</b> <b>(int, int8_signed_elt) kind</b> <br/> | Int8_unsigned <b>:</b> <b>(int, int8_unsigned_elt) kind</b> <br/> | Int16_signed <b>:</b> <b>(int, int16_signed_elt) kind</b> <br/> | Int16_unsigned <b>:</b> <b>(int, int16_unsigned_elt) kind</b> <br/> | Int32 <b>:</b> <b>(int32, int32_elt) kind</b> <br/> | Int64 <b>:</b> <b>(int64, int64_elt) kind</b> <br/> | Int <b>:</b> <b>(int, int_elt) kind</b> <br/> | Nativeint <b>:</b> <b>(nativeint, nativeint_elt) kind</b> <br/> | Complex32 <b>:</b> <b>(Complex.t, complex32_elt) kind</b> <br/> | Complex64 <b>:</b> <b>(Complex.t, complex64_elt) kind</b> <br/> | Char <b>:</b> <b>(char, int8_unsigned_elt) kind</b> <br/> | Float16 <b>:</b> <b>(float, float16_elt) kind</b></p>

<p>To each element kind is associated an OCaml type, which is the type of OCaml values that can be stored in the Bigarray or read back from it. This type is not necessarily the same as the type of the array elements proper: for instance, a Bigarray whose elements are of kind <b>float32_elt</b> contains 32-bit single precision floats, but reading or writing one of its elements from OCaml uses the OCaml type <b>float</b> , which is 64-bit double precision floats.</p>
<p>The GADT type <b>('a, 'b) kind</b> captures this association of an OCaml type <b>'a</b> for values read or written in the Bigarray, and of an element kind <b>'b</b> which represents the actual contents of the Bigarray. Its constructors list all possible associations of OCaml types with element kinds, and are re-exported below for backward-compatibility reasons.</p>
<p>Using a generalized algebraic datatype (GADT) here allows writing well-typed polymorphic functions whose return type depend on the argument type, such as:</p>

<pre>  let zero : type a b. (a, b) kind -&gt; a = function
    | Float32 -&gt; 0.0 | Complex32 -&gt; Complex.zero
    | Float64 -&gt; 0.0 | Complex64 -&gt; Complex.zero
    | Float16 -&gt; 0.0
    | Int8_signed -&gt; 0 | Int8_unsigned -&gt; 0
    | Int16_signed -&gt; 0 | Int16_unsigned -&gt; 0
    | Int32 -&gt; 0l | Int64 -&gt; 0L
    | Int -&gt; 0 | Nativeint -&gt; 0n
    | Char -&gt; '\000'
</pre>

<p><b>Since</b> 5.2 Constructor Float16 for the GADT.</p>

<p><i>val float16</i> : <b>(float, float16_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><b>Since</b> 5.2</p>

<p><i>val float32</i> : <b>(float, float32_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val float64</i> : <b>(float, float64_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val complex32</i> : <b>(Complex.t, complex32_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val complex64</i> : <b>(Complex.t, complex64_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val int8_signed</i> : <b>(int, int8_signed_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val int8_unsigned</i> : <b>(int, int8_unsigned_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val int16_signed</i> : <b>(int, int16_signed_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val int16_unsigned</i> : <b>(int, int16_unsigned_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val int</i> : <b>(int, int_elt) kind</b></p>
<p>See <b>Bigarray.char</b> and <b>Bigarray.elementkinds</b> .</p>
<p>Beware that this is a bigarray containing OCaml integers (signed, 31 bits on 32-bit architectures, 63 bits on 64-bit architectures), which does not match the <b>C</b> int type.</p>

<p><i>val int32</i> : <b>(int32, int32_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val int64</i> : <b>(int64, int64_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val nativeint</i> : <b>(nativeint, nativeint_elt) kind</b></p>
<p>See <b>Bigarray.char</b> .</p>

<p><i>val char</i> : <b>(char, int8_unsigned_elt) kind</b></p>
<p>As shown by the types of the values above, Bigarrays of kind <b>float16_elt</b> , <b>float32_elt</b> and <b>float64_elt</b> are accessed using the OCaml type <b>float</b> . Bigarrays of complex kinds <b>complex32_elt</b> , <b>complex64_elt</b> are accessed with the OCaml type <b>Complex.t</b> . Bigarrays of integer kinds are accessed using the smallest OCaml integer type large enough to represent the array elements: <b>int</b> for 8- and 16-bit integer Bigarrays, as well as OCaml-integer Bigarrays; <b>int32</b> for 32-bit integer Bigarrays; <b>int64</b> for 64-bit integer Bigarrays; and <b>nativeint</b> for platform-native integer Bigarrays. Finally, Bigarrays of kind <b>int8_unsigned_elt</b> can also be accessed as arrays of characters instead of arrays of small integers, by using the kind value <b>char</b> instead of <b>int8_unsigned</b> .</p>

<p><i>val kind_size_in_bytes</i> : <b>('a, 'b) kind -&gt; int</b></p>

<p><b>kind_size_in_bytes k</b> is the number of bytes used to store an element of type <b>k</b> .</p>

<p><b>Since</b> 4.03</p>

 <h3>Array layouts</h3>
<p><i>type c_layout</i> = <br/> | C_layout_typ</p>

<p>See <b>Bigarray.fortran_layout</b> .</p>

<p><i>type fortran_layout</i> = <br/> | Fortran_layout_typ</p>

<p>To facilitate interoperability with existing C and Fortran code, this library supports two different memory layouts for Bigarrays, one compatible with the C conventions, the other compatible with the Fortran conventions.</p>
<p>In the C-style layout, array indices start at 0, and multi-dimensional arrays are laid out in row-major format. That is, for a two-dimensional array, all elements of row 0 are contiguous in memory, followed by all elements of row 1, etc. In other terms, the array elements at <b>(x,y)</b> and <b>(x, y+1)</b> are adjacent in memory.</p>
<p>In the Fortran-style layout, array indices start at 1, and multi-dimensional arrays are laid out in column-major format. That is, for a two-dimensional array, all elements of column 0 are contiguous in memory, followed by all elements of column 1, etc. In other terms, the array elements at <b>(x,y)</b> and <b>(x+1, y)</b> are adjacent in memory.</p>
<p>Each layout style is identified at the type level by the phantom types <b>Bigarray.c_layout</b> and <b>Bigarray.fortran_layout</b> respectively.</p>

 <h3>Supported layouts</h3>
<p>The GADT type <b>'a layout</b> represents one of the two supported memory layouts: C-style or Fortran-style. Its constructors are re-exported as values below for backward-compatibility reasons.</p>
<p><i>type</i> <b>'a</b> <i>layout</i> = <br/> | C_layout <b>:</b> <b>c_layout layout</b> <br/> | Fortran_layout <b>:</b> <b>fortran_layout layout</b></p>

<p><i>val c_layout</i> : <b>c_layout layout</b></p>

<p><i>val fortran_layout</i> : <b>fortran_layout layout</b></p>

 <h3>Generic arrays (of arbitrarily many dimensions)</h3>
<p><i>module Genarray :</i> <b>sig end</b></p>

 <h3>Zero-dimensional arrays</h3>
<p><i>module Array0 :</i> <b>sig end</b></p>

<p>Zero-dimensional arrays. The <b>Array0</b> structure provides operations similar to those of <b>Bigarray.Genarray</b> , but specialized to the case of zero-dimensional arrays that only contain a single scalar value. Statically knowing the number of dimensions of the array allows faster operations, and more precise static type-checking.</p>

<p><b>Since</b> 4.05</p>

 <h3>One-dimensional arrays</h3>
<p><i>module Array1 :</i> <b>sig end</b></p>

<p>One-dimensional arrays. The <b>Array1</b> structure provides operations similar to those of <b>Bigarray.Genarray</b> , but specialized to the case of one-dimensional arrays. (The <b>Bigarray.Array2</b> and <b>Bigarray.Array3</b> structures below provide operations specialized for two- and three-dimensional arrays.) Statically knowing the number of dimensions of the array allows faster operations, and more precise static type-checking.</p>

 <h3>Two-dimensional arrays</h3>
<p><i>module Array2 :</i> <b>sig end</b></p>

<p>Two-dimensional arrays. The <b>Array2</b> structure provides operations similar to those of <b>Bigarray.Genarray</b> , but specialized to the case of two-dimensional arrays.</p>

 <h3>Three-dimensional arrays</h3>
<p><i>module Array3 :</i> <b>sig end</b></p>

<p>Three-dimensional arrays. The <b>Array3</b> structure provides operations similar to those of <b>Bigarray.Genarray</b> , but specialized to the case of three-dimensional arrays.</p>

 <h3>Coercions between generic Bigarrays and fixed-dimension Bigarrays</h3>
<p><i>val genarray_of_array0</i> : <b>('a, 'b, 'c) Array0.t -&gt; ('a, 'b, 'c) Genarray.t</b></p>
<p>Return the generic Bigarray corresponding to the given zero-dimensional Bigarray.</p>

<p><b>Since</b> 4.05</p>

<p><i>val genarray_of_array1</i> : <b>('a, 'b, 'c) Array1.t -&gt; ('a, 'b, 'c) Genarray.t</b></p>
<p>Return the generic Bigarray corresponding to the given one-dimensional Bigarray.</p>

<p><i>val genarray_of_array2</i> : <b>('a, 'b, 'c) Array2.t -&gt; ('a, 'b, 'c) Genarray.t</b></p>
<p>Return the generic Bigarray corresponding to the given two-dimensional Bigarray.</p>

<p><i>val genarray_of_array3</i> : <b>('a, 'b, 'c) Array3.t -&gt; ('a, 'b, 'c) Genarray.t</b></p>
<p>Return the generic Bigarray corresponding to the given three-dimensional Bigarray.</p>

<p><i>val array0_of_genarray</i> : <b>('a, 'b, 'c) Genarray.t -&gt; ('a, 'b, 'c) Array0.t</b></p>
<p>Return the zero-dimensional Bigarray corresponding to the given generic Bigarray.</p>

<p><b>Since</b> 4.05</p>

<p><b>Raises Invalid_argument</b> if the generic Bigarray does not have exactly zero dimension.</p>

<p><i>val array1_of_genarray</i> : <b>('a, 'b, 'c) Genarray.t -&gt; ('a, 'b, 'c) Array1.t</b></p>
<p>Return the one-dimensional Bigarray corresponding to the given generic Bigarray.</p>

<p><b>Raises Invalid_argument</b> if the generic Bigarray does not have exactly one dimension.</p>

<p><i>val array2_of_genarray</i> : <b>('a, 'b, 'c) Genarray.t -&gt; ('a, 'b, 'c) Array2.t</b></p>
<p>Return the two-dimensional Bigarray corresponding to the given generic Bigarray.</p>

<p><b>Raises Invalid_argument</b> if the generic Bigarray does not have exactly two dimensions.</p>

<p><i>val array3_of_genarray</i> : <b>('a, 'b, 'c) Genarray.t -&gt; ('a, 'b, 'c) Array3.t</b></p>
<p>Return the three-dimensional Bigarray corresponding to the given generic Bigarray.</p>

<p><b>Raises Invalid_argument</b> if the generic Bigarray does not have exactly three dimensions.</p>

 <h3>Re-shaping Bigarrays</h3>
<p><i>val reshape</i> : <b>('a, 'b, 'c) Genarray.t -&gt;</b> <b>int array -&gt; ('a, 'b, 'c) Genarray.t</b></p>

<p><b>reshape b [|d1;...;dN|]</b> converts the Bigarray <b>b</b> to a <b>N</b> -dimensional array of dimensions <b>d1</b> ... <b>dN</b> . The returned array and the original array <b>b</b> share their data and have the same layout. For instance, assuming that <b>b</b> is a one-dimensional array of dimension 12, <b>reshape b [|3;4|]</b> returns a two-dimensional array <b>b'</b> of dimensions 3 and 4. If <b>b</b> has C layout, the element <b>(x,y)</b> of <b>b'</b> corresponds to the element <b>x * 3 + y</b> of <b>b</b> . If <b>b</b> has Fortran layout, the element <b>(x,y)</b> of <b>b'</b> corresponds to the element <b>x + (y - 1) * 4</b> of <b>b</b> . The returned Bigarray must have exactly the same number of elements as the original Bigarray <b>b</b> . That is, the product of the dimensions of <b>b</b> must be equal to <b>i1 * ... * iN</b> . Otherwise, <b>Invalid_argument</b> is raised.</p>

<p><i>val reshape_0</i> : <b>('a, 'b, 'c) Genarray.t -&gt; ('a, 'b, 'c) Array0.t</b></p>
<p>Specialized version of <b>Bigarray.reshape</b> for reshaping to zero-dimensional arrays.</p>

<p><b>Since</b> 4.05</p>

<p><i>val reshape_1</i> : <b>('a, 'b, 'c) Genarray.t -&gt; int -&gt; ('a, 'b, 'c) Array1.t</b></p>
<p>Specialized version of <b>Bigarray.reshape</b> for reshaping to one-dimensional arrays.</p>

<p><i>val reshape_2</i> : <b>('a, 'b, 'c) Genarray.t -&gt;</b> <b>int -&gt; int -&gt; ('a, 'b, 'c) Array2.t</b></p>
<p>Specialized version of <b>Bigarray.reshape</b> for reshaping to two-dimensional arrays.</p>

<p><i>val reshape_3</i> : <b>('a, 'b, 'c) Genarray.t -&gt;</b> <b>int -&gt; int -&gt; int -&gt; ('a, 'b, 'c) Array3.t</b></p>
<p>Specialized version of <b>Bigarray.reshape</b> for reshaping to three-dimensional arrays.</p>

 <h3>Bigarrays and concurrency safety</h3>
<p>Care must be taken when concurrently accessing bigarrays from multiple domains: accessing a bigarray will never crash a program, but unsynchronized accesses might yield surprising (non-sequentially-consistent) results.</p>
 <h3>Atomicity</h3>
<p>Every bigarray operation that accesses more than one array element is not atomic. This includes slicing, bliting, and filling bigarrays.</p>
<p>For example, consider the following program:</p>
<pre><b>open Bigarray</b>
let size = 100_000_000
let a = Array1.init Int C_layout size (fun _ -&gt; 1)
let update f a () =
  for i = 0 to size - 1 do a.{i} &lt;- f a.{i} done
let d1 = Domain.spawn (update (fun x -&gt; x + 1) a)
let d2 = Domain.spawn (update (fun x -&gt; 2 * x + 1) a)
let () = Domain.join d1; Domain.join d2
</pre>
<p>After executing this code, each field of the bigarray <b>a</b> is either <b>2</b> , <b>3</b> , <b>4</b> or <b>5</b> . If atomicity is required, then the user must implement their own synchronization (for example, using <b>Mutex.t</b> ).</p>
 <h3>Data races</h3>
<p>If two domains only access disjoint parts of the bigarray, then the observed behaviour is the equivalent to some sequential interleaving of the operations from the two domains.</p>
<p>A data race is said to occur when two domains access the same bigarray element without synchronization and at least one of the accesses is a write. In the absence of data races, the observed behaviour is equivalent to some sequential interleaving of the operations from different domains.</p>
<p>Whenever possible, data races should be avoided by using synchronization to mediate the accesses to the bigarray elements.</p>
<p>Indeed, in the presence of data races, programs will not crash but the observed behaviour may not be equivalent to any sequential interleaving of operations from different domains.</p>
 <h3>Tearing</h3>
<p>Bigarrays have a distinct caveat in the presence of data races: concurrent bigarray operations might produce surprising values due to tearing. More precisely, the interleaving of partial writes and reads might create values that would not exist with a sequential execution. For instance, at the end of</p>
<pre><b>let res = Array1.init Complex64 c_layout size (fun _ -&gt; Complex.zero)</b>
let d1 = Domain.spawn (fun () -&gt; Array1.fill res Complex.one)
let d2 = Domain.spawn (fun () -&gt; Array1.fill res Complex.i)
let () = Domain.join d1; Domain.join d2
</pre>
<p>the <b>res</b> bigarray might contain values that are neither <b>Complex.i</b> nor <b>Complex.one</b> (for instance <b>1 + i</b> ).</p>
