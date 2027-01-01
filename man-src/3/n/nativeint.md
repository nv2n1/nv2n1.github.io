---
title: "Nativeint(3)"
name: "nativeint"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nativeint/"
description: "Nativeint – Processor-native integers."
---

<p>Nativeint – Processor-native integers.</p> <h2>Module</h2>
<p>Module Nativeint</p> <h2>Documentation</h2>
<p>Module <b>Nativeint</b> <br/> : <b>sig end</b></p>

<p>Processor-native integers.</p>
<p>This module provides operations on the type <b>nativeint</b> of signed 32-bit integers (on 32-bit platforms) or signed 64-bit integers (on 64-bit platforms). This integer type has exactly the same width as that of a pointer type in the C compiler. All arithmetic operations over <b>nativeint</b> are taken modulo 2^32 or 2^64 depending on the word size of the architecture.</p>
<p>Performance notice: values of type <b>nativeint</b> occupy more memory space than values of type <b>int</b> , and arithmetic operations on <b>nativeint</b> are generally slower than those on <b>int</b> . Use <b>nativeint</b> only when the application requires the extra bit of precision over the <b>int</b> type.</p>
<p>Literals for native integers are suffixed by n:</p>
<pre>     let zero: nativeint = 0n
     let one: nativeint = 1n
     let m_one: nativeint = -1n
    
</pre>

<p><i>val zero</i> : <b>nativeint</b></p>
<p>The native integer 0.</p>

<p><i>val one</i> : <b>nativeint</b></p>
<p>The native integer 1.</p>

<p><i>val minus_one</i> : <b>nativeint</b></p>
<p>The native integer -1.</p>

<p><i>val neg</i> : <b>nativeint -&gt; nativeint</b></p>
<p>Unary negation.</p>

<p><i>val add</i> : <b>nativeint -&gt; nativeint -&gt; nativeint</b></p>
<p>Addition.</p>

<p><i>val sub</i> : <b>nativeint -&gt; nativeint -&gt; nativeint</b></p>
<p>Subtraction.</p>

<p><i>val mul</i> : <b>nativeint -&gt; nativeint -&gt; nativeint</b></p>
<p>Multiplication.</p>

<p><i>val div</i> : <b>nativeint -&gt; nativeint -&gt; nativeint</b></p>
<p>Integer division. This division rounds the real quotient of its arguments towards zero, as specified for <b>(/)</b> .</p>

<p><b>Raises Division_by_zero</b> if the second argument is zero.</p>

<p><i>val unsigned_div</i> : <b>nativeint -&gt; nativeint -&gt; nativeint</b></p>
<p>Same as <b>Nativeint.div</b> , except that arguments and result are interpreted as unsigned native integers.</p>

<p><b>Since</b> 4.08</p>

<p><i>val rem</i> : <b>nativeint -&gt; nativeint -&gt; nativeint</b></p>
<p>Integer remainder. If <b>y</b> is not zero, the result of <b>Nativeint.rem x y</b> satisfies the following properties: <b>Nativeint.zero &lt;= Nativeint.rem x y &lt; Nativeint.abs y</b> and <b>x = Nativeint.add (Nativeint.mul (Nativeint.div x y) y)</b> <br/> (Nativeint.rem x y) . If <b>y = 0</b> , <b>Nativeint.rem x y</b> raises <b>Division_by_zero</b> .</p>

<p><i>val unsigned_rem</i> : <b>nativeint -&gt; nativeint -&gt; nativeint</b></p>
<p>Same as <b>Nativeint.rem</b> , except that arguments and result are interpreted as unsigned native integers.</p>

<p><b>Since</b> 4.08</p>

<p><i>val succ</i> : <b>nativeint -&gt; nativeint</b></p>
<p>Successor. <b>Nativeint.succ x</b> is <b>Nativeint.add x Nativeint.one</b> .</p>

<p><i>val pred</i> : <b>nativeint -&gt; nativeint</b></p>
<p>Predecessor. <b>Nativeint.pred x</b> is <b>Nativeint.sub x Nativeint.one</b> .</p>

<p><i>val abs</i> : <b>nativeint -&gt; nativeint</b></p>

<p><b>abs x</b> is the absolute value of <b>x</b> . On <b>min_int</b> this is <b>min_int</b> itself and thus remains negative.</p>

<p><i>val size</i> : <b>int</b></p>
<p>The size in bits of a native integer. This is equal to <b>32</b> on a 32-bit platform and to <b>64</b> on a 64-bit platform.</p>

<p><i>val max_int</i> : <b>nativeint</b></p>
<p>The greatest representable native integer, either 2^31 - 1 on a 32-bit platform, or 2^63 - 1 on a 64-bit platform.</p>

<p><i>val min_int</i> : <b>nativeint</b></p>
<p>The smallest representable native integer, either -2^31 on a 32-bit platform, or -2^63 on a 64-bit platform.</p>

<p><i>val logand</i> : <b>nativeint -&gt; nativeint -&gt; nativeint</b></p>
<p>Bitwise logical and.</p>

<p><i>val logor</i> : <b>nativeint -&gt; nativeint -&gt; nativeint</b></p>
<p>Bitwise logical or.</p>

<p><i>val logxor</i> : <b>nativeint -&gt; nativeint -&gt; nativeint</b></p>
<p>Bitwise logical exclusive or.</p>

<p><i>val lognot</i> : <b>nativeint -&gt; nativeint</b></p>
<p>Bitwise logical negation.</p>

<p><i>val shift_left</i> : <b>nativeint -&gt; int -&gt; nativeint</b></p>

<p><b>Nativeint.shift_left x y</b> shifts <b>x</b> to the left by <b>y</b> bits. The result is unspecified if <b>y &lt; 0</b> or <b>y &gt;= bitsize</b> , where <b>bitsize</b> is <b>32</b> on a 32-bit platform and <b>64</b> on a 64-bit platform.</p>

<p><i>val shift_right</i> : <b>nativeint -&gt; int -&gt; nativeint</b></p>

<p><b>Nativeint.shift_right x y</b> shifts <b>x</b> to the right by <b>y</b> bits. This is an arithmetic shift: the sign bit of <b>x</b> is replicated and inserted in the vacated bits. The result is unspecified if <b>y &lt; 0</b> or <b>y &gt;= bitsize</b> .</p>

<p><i>val shift_right_logical</i> : <b>nativeint -&gt; int -&gt; nativeint</b></p>

<p><b>Nativeint.shift_right_logical x y</b> shifts <b>x</b> to the right by <b>y</b> bits. This is a logical shift: zeroes are inserted in the vacated bits regardless of the sign of <b>x</b> . The result is unspecified if <b>y &lt; 0</b> or <b>y &gt;= bitsize</b> .</p>

<p><i>val of_int</i> : <b>int -&gt; nativeint</b></p>
<p>Convert the given integer (type <b>int</b> ) to a native integer (type <b>nativeint</b> ).</p>

<p><i>val to_int</i> : <b>nativeint -&gt; int</b></p>
<p>Convert the given native integer (type <b>nativeint</b> ) to an integer (type <b>int</b> ). The high-order bit is lost during the conversion.</p>

<p><i>val unsigned_to_int</i> : <b>nativeint -&gt; int option</b></p>
<p>Same as <b>Nativeint.to_int</b> , but interprets the argument as an unsigned integer. Returns <b>None</b> if the unsigned value of the argument cannot fit into an <b>int</b> .</p>

<p><b>Since</b> 4.08</p>

<p><i>val of_float</i> : <b>float -&gt; nativeint</b></p>
<p>Convert the given floating-point number to a native integer, discarding the fractional part (truncate towards 0). If the truncated floating-point number is outside the range [ <b>Nativeint.min_int</b> , <b>Nativeint.max_int</b> ], no exception is raised, and an unspecified, platform-dependent integer is returned.</p>

<p><i>val to_float</i> : <b>nativeint -&gt; float</b></p>
<p>Convert the given native integer to a floating-point number.</p>

<p><i>val of_int32</i> : <b>int32 -&gt; nativeint</b></p>
<p>Convert the given 32-bit integer (type <b>int32</b> ) to a native integer.</p>

<p><i>val to_int32</i> : <b>nativeint -&gt; int32</b></p>
<p>Convert the given native integer to a 32-bit integer (type <b>int32</b> ). On 64-bit platforms, the 64-bit native integer is taken modulo 2^32, i.e. the top 32 bits are lost. On 32-bit platforms, the conversion is exact.</p>

<p><i>val of_string</i> : <b>string -&gt; nativeint</b></p>
<p>Convert the given string to a native integer. The string is read in decimal (by default, or if the string begins with <b>0u</b> ) or in hexadecimal, octal or binary if the string begins with <b>0x</b> , <b>0o</b> or <b>0b</b> respectively.</p>
<p>The <b>0u</b> prefix reads the input as an unsigned integer in the range <b>[0, 2*Nativeint.max_int+1]</b> . If the input exceeds <b>Nativeint.max_int</b> it is converted to the signed integer <b>Int64.min_int + input - Nativeint.max_int - 1</b> .</p>

<p><b>Raises Failure</b> if the given string is not a valid representation of an integer, or if the integer represented exceeds the range of integers representable in type <b>nativeint</b> .</p>

<p><i>val of_string_opt</i> : <b>string -&gt; nativeint option</b></p>
<p>Same as <b>of_string</b> , but return <b>None</b> instead of raising.</p>

<p><b>Since</b> 4.05</p>

<p><i>val to_string</i> : <b>nativeint -&gt; string</b></p>
<p>Return the string representation of its argument, in decimal.</p>

<p><i>type t</i> = <b>nativeint</b></p>

<p>An alias for the type of native integers.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>The comparison function for native integers, with the same specification as <b>compare</b> . Along with the type <b>t</b> , this function <b>compare</b> allows the module <b>Nativeint</b> to be passed as argument to the functors <b>Set.Make</b> and <b>Map.Make</b> .</p>

<p><i>val unsigned_compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>Same as <b>Nativeint.compare</b> , except that arguments are interpreted as unsigned native integers.</p>

<p><b>Since</b> 4.08</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>The equal function for native ints.</p>

<p><b>Since</b> 4.03</p>

<p><i>val min</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Return the smaller of the two arguments.</p>

<p><b>Since</b> 4.13</p>

<p><i>val max</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Return the greater of the two arguments.</p>

<p><b>Since</b> 4.13</p>

<p><i>val seeded_hash</i> : <b>int -&gt; t -&gt; int</b></p>
<p>A seeded hash function for native ints, with the same output value as <b>Hashtbl.seeded_hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val hash</i> : <b>t -&gt; int</b></p>
<p>An unseeded hash function for native ints, with the same output value as <b>Hashtbl.hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.Make</b> .</p>

<p><b>Since</b> 5.1</p>
