---
title: "Int64(3)"
name: "int64"
section: "3"
letter: "i"
url: "/docs/linux/man/3-int64/"
description: "Int64 – 64-bit integers."
---

<p>Int64 – 64-bit integers.</p> <h2>Module</h2>
<p>Module Int64</p> <h2>Documentation</h2>
<p>Module <b>Int64</b> <br/> : <b>sig end</b></p>

<p>64-bit integers.</p>
<p>This module provides operations on the type <b>int64</b> of signed 64-bit integers. Unlike the built-in <b>int</b> type, the type <b>int64</b> is guaranteed to be exactly 64-bit wide on all platforms. All arithmetic operations over <b>int64</b> are taken modulo 2^64</p>
<p>Performance notice: values of type <b>int64</b> occupy more memory space than values of type <b>int</b> , and arithmetic operations on <b>int64</b> are generally slower than those on <b>int</b> . Use <b>int64</b> only when the application requires exact 64-bit arithmetic.</p>
<p>Literals for 64-bit integers are suffixed by L:</p>
<pre>      let zero: int64 = 0L
      let one: int64 = 1L
      let m_one: int64 = -1L
    
</pre>

<p><i>val zero</i> : <b>int64</b></p>
<p>The 64-bit integer 0.</p>

<p><i>val one</i> : <b>int64</b></p>
<p>The 64-bit integer 1.</p>

<p><i>val minus_one</i> : <b>int64</b></p>
<p>The 64-bit integer -1.</p>

<p><i>val neg</i> : <b>int64 -&gt; int64</b></p>
<p>Unary negation.</p>

<p><i>val add</i> : <b>int64 -&gt; int64 -&gt; int64</b></p>
<p>Addition.</p>

<p><i>val sub</i> : <b>int64 -&gt; int64 -&gt; int64</b></p>
<p>Subtraction.</p>

<p><i>val mul</i> : <b>int64 -&gt; int64 -&gt; int64</b></p>
<p>Multiplication.</p>

<p><i>val div</i> : <b>int64 -&gt; int64 -&gt; int64</b></p>
<p>Integer division.</p>

<p><b>Raises Division_by_zero</b> if the second argument is zero. This division rounds the real quotient of its arguments towards zero, as specified for <b>(/)</b> .</p>

<p><i>val unsigned_div</i> : <b>int64 -&gt; int64 -&gt; int64</b></p>
<p>Same as <b>Int64.div</b> , except that arguments and result are interpreted as unsigned 64-bit integers.</p>

<p><b>Since</b> 4.08</p>

<p><i>val rem</i> : <b>int64 -&gt; int64 -&gt; int64</b></p>
<p>Integer remainder. If <b>y</b> is not zero, the result of <b>Int64.rem x y</b> satisfies the following property: <b>x = Int64.add (Int64.mul (Int64.div x y) y) (Int64.rem x y)</b> . If <b>y = 0</b> , <b>Int64.rem x y</b> raises <b>Division_by_zero</b> .</p>

<p><i>val unsigned_rem</i> : <b>int64 -&gt; int64 -&gt; int64</b></p>
<p>Same as <b>Int64.rem</b> , except that arguments and result are interpreted as unsigned 64-bit integers.</p>

<p><b>Since</b> 4.08</p>

<p><i>val succ</i> : <b>int64 -&gt; int64</b></p>
<p>Successor. <b>Int64.succ x</b> is <b>Int64.add x Int64.one</b> .</p>

<p><i>val pred</i> : <b>int64 -&gt; int64</b></p>
<p>Predecessor. <b>Int64.pred x</b> is <b>Int64.sub x Int64.one</b> .</p>

<p><i>val abs</i> : <b>int64 -&gt; int64</b></p>

<p><b>abs x</b> is the absolute value of <b>x</b> . On <b>min_int</b> this is <b>min_int</b> itself and thus remains negative.</p>

<p><i>val max_int</i> : <b>int64</b></p>
<p>The greatest representable 64-bit integer, 2^63 - 1.</p>

<p><i>val min_int</i> : <b>int64</b></p>
<p>The smallest representable 64-bit integer, -2^63.</p>

<p><i>val logand</i> : <b>int64 -&gt; int64 -&gt; int64</b></p>
<p>Bitwise logical and.</p>

<p><i>val logor</i> : <b>int64 -&gt; int64 -&gt; int64</b></p>
<p>Bitwise logical or.</p>

<p><i>val logxor</i> : <b>int64 -&gt; int64 -&gt; int64</b></p>
<p>Bitwise logical exclusive or.</p>

<p><i>val lognot</i> : <b>int64 -&gt; int64</b></p>
<p>Bitwise logical negation.</p>

<p><i>val shift_left</i> : <b>int64 -&gt; int -&gt; int64</b></p>

<p><b>Int64.shift_left x y</b> shifts <b>x</b> to the left by <b>y</b> bits. The result is unspecified if <b>y &lt; 0</b> or <b>y &gt;= 64</b> .</p>

<p><i>val shift_right</i> : <b>int64 -&gt; int -&gt; int64</b></p>

<p><b>Int64.shift_right x y</b> shifts <b>x</b> to the right by <b>y</b> bits. This is an arithmetic shift: the sign bit of <b>x</b> is replicated and inserted in the vacated bits. The result is unspecified if <b>y &lt; 0</b> or <b>y &gt;= 64</b> .</p>

<p><i>val shift_right_logical</i> : <b>int64 -&gt; int -&gt; int64</b></p>

<p><b>Int64.shift_right_logical x y</b> shifts <b>x</b> to the right by <b>y</b> bits. This is a logical shift: zeroes are inserted in the vacated bits regardless of the sign of <b>x</b> . The result is unspecified if <b>y &lt; 0</b> or <b>y &gt;= 64</b> .</p>

<p><i>val of_int</i> : <b>int -&gt; int64</b></p>
<p>Convert the given integer (type <b>int</b> ) to a 64-bit integer (type <b>int64</b> ).</p>

<p><i>val to_int</i> : <b>int64 -&gt; int</b></p>
<p>Convert the given 64-bit integer (type <b>int64</b> ) to an integer (type <b>int</b> ). On 64-bit platforms, the 64-bit integer is taken modulo 2^63, i.e. the high-order bit is lost during the conversion. On 32-bit platforms, the 64-bit integer is taken modulo 2^31, i.e. the top 33 bits are lost during the conversion.</p>

<p><i>val unsigned_to_int</i> : <b>int64 -&gt; int option</b></p>
<p>Same as <b>Int64.to_int</b> , but interprets the argument as an unsigned integer. Returns <b>None</b> if the unsigned value of the argument cannot fit into an <b>int</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val of_float</i> : <b>float -&gt; int64</b></p>
<p>Convert the given floating-point number to a 64-bit integer, discarding the fractional part (truncate towards 0). If the truncated floating-point number is outside the range [ <b>Int64.min_int</b> , <b>Int64.max_int</b> ], no exception is raised, and an unspecified, platform-dependent integer is returned.</p>

<p><i>val to_float</i> : <b>int64 -&gt; float</b></p>
<p>Convert the given 64-bit integer to a floating-point number.</p>

<p><i>val of_int32</i> : <b>int32 -&gt; int64</b></p>
<p>Convert the given 32-bit integer (type <b>int32</b> ) to a 64-bit integer (type <b>int64</b> ).</p>

<p><i>val to_int32</i> : <b>int64 -&gt; int32</b></p>
<p>Convert the given 64-bit integer (type <b>int64</b> ) to a 32-bit integer (type <b>int32</b> ). The 64-bit integer is taken modulo 2^32, i.e. the top 32 bits are lost during the conversion.</p>

<p><i>val of_nativeint</i> : <b>nativeint -&gt; int64</b></p>
<p>Convert the given native integer (type <b>nativeint</b> ) to a 64-bit integer (type <b>int64</b> ).</p>

<p><i>val to_nativeint</i> : <b>int64 -&gt; nativeint</b></p>
<p>Convert the given 64-bit integer (type <b>int64</b> ) to a native integer. On 32-bit platforms, the 64-bit integer is taken modulo 2^32. On 64-bit platforms, the conversion is exact.</p>

<p><i>val of_string</i> : <b>string -&gt; int64</b></p>
<p>Convert the given string to a 64-bit integer. The string is read in decimal (by default, or if the string begins with <b>0u</b> ) or in hexadecimal, octal or binary if the string begins with <b>0x</b> , <b>0o</b> or <b>0b</b> respectively.</p>
<p>The <b>0u</b> prefix reads the input as an unsigned integer in the range <b>[0, 2*Int64.max_int+1]</b> . If the input exceeds <b>Int64.max_int</b> it is converted to the signed integer <b>Int64.min_int + input - Int64.max_int - 1</b> .</p>
<p>The <b>_</b> (underscore) character can appear anywhere in the string and is ignored.</p>

<p><b>Raises Failure</b> if the given string is not a valid representation of an integer, or if the integer represented exceeds the range of integers representable in type <b>int64</b> .</p>

<p><i>val of_string_opt</i> : <b>string -&gt; int64 option</b></p>
<p>Same as <b>of_string</b> , but return <b>None</b> instead of raising.</p>

<p><b>Since</b> 4.05</p>

<p><i>val to_string</i> : <b>int64 -&gt; string</b></p>
<p>Return the string representation of its argument, in decimal.</p>

<p><i>val bits_of_float</i> : <b>float -&gt; int64</b></p>
<p>Return the internal representation of the given float according to the IEEE 754 floating-point 'double format' bit layout. Bit 63 of the result represents the sign of the float; bits 62 to 52 represent the (biased) exponent; bits 51 to 0 represent the mantissa.</p>

<p><i>val float_of_bits</i> : <b>int64 -&gt; float</b></p>
<p>Return the floating-point number whose internal representation, according to the IEEE 754 floating-point 'double format' bit layout, is the given <b>int64</b> .</p>

<p><i>type t</i> = <b>int64</b></p>

<p>An alias for the type of 64-bit integers.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>The comparison function for 64-bit integers, with the same specification as <b>compare</b> . Along with the type <b>t</b> , this function <b>compare</b> allows the module <b>Int64</b> to be passed as argument to the functors <b>Set.Make</b> and <b>Map.Make</b> .</p>

<p><i>val unsigned_compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>Same as <b>Int64.compare</b> , except that arguments are interpreted as unsigned 64-bit integers.</p>

<p><b>Since</b> 4.08</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>The equal function for int64s.</p>

<p><b>Since</b> 4.03</p>

<p><i>val min</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Return the smaller of the two arguments.</p>

<p><b>Since</b> 4.13</p>

<p><i>val max</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Return the greater of the two arguments.</p>

<p><b>Since</b> 4.13</p>

<p><i>val seeded_hash</i> : <b>int -&gt; t -&gt; int</b></p>
<p>A seeded hash function for 64-bit ints, with the same output value as <b>Hashtbl.seeded_hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val hash</i> : <b>t -&gt; int</b></p>
<p>An unseeded hash function for 64-bit ints, with the same output value as <b>Hashtbl.hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.Make</b> .</p>

<p><b>Since</b> 5.1</p>
