---
title: "Targetint(3)"
name: "targetint"
section: "3"
letter: "t"
url: "/docs/linux/man/3-targetint/"
description: "Targetint – Target processor-native integers."
---

<p>Targetint – Target processor-native integers.</p> <h2>Module</h2>
<p>Module Targetint</p> <h2>Documentation</h2>
<p>Module <b>Targetint</b> <br/> : <b>sig end</b></p>

<p>Target processor-native integers.</p>
<p>This module provides operations on the type of signed 32-bit integers (on 32-bit target platforms) or signed 64-bit integers (on 64-bit target platforms). This integer type has exactly the same width as that of a pointer type in the C compiler. All arithmetic operations over are taken modulo 2^32 or 2^64 depending on the word size of the target architecture.</p>
<p>Warning: this module is unstable and part of <b>Compiler_libs</b> .</p>

<p><i>type t</i></p>

<p>The type of target integers.</p>

<p><i>val zero</i> : <b>t</b></p>
<p>The target integer 0.</p>

<p><i>val one</i> : <b>t</b></p>
<p>The target integer 1.</p>

<p><i>val minus_one</i> : <b>t</b></p>
<p>The target integer -1.</p>

<p><i>val neg</i> : <b>t -&gt; t</b></p>
<p>Unary negation.</p>

<p><i>val add</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Addition.</p>

<p><i>val sub</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Subtraction.</p>

<p><i>val mul</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Multiplication.</p>

<p><i>val div</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Integer division. Raise <b>Division_by_zero</b> if the second argument is zero. This division rounds the real quotient of its arguments towards zero, as specified for <b>(/)</b> .</p>

<p><i>val unsigned_div</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Same as <b>Targetint.div</b> , except that arguments and result are interpreted as unsigned integers.</p>

<p><i>val rem</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Integer remainder. If <b>y</b> is not zero, the result of <b>Targetint.rem x y</b> satisfies the following properties: <b>Targetint.zero &lt;= Nativeint.rem x y &lt; Targetint.abs y</b> and <b>x = Targetint.add (Targetint.mul (Targetint.div x y) y)</b> <br/> (Targetint.rem x y) . If <b>y = 0</b> , <b>Targetint.rem x y</b> raises <b>Division_by_zero</b> .</p>

<p><i>val unsigned_rem</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Same as <b>Targetint.rem</b> , except that arguments and result are interpreted as unsigned integers.</p>

<p><i>val succ</i> : <b>t -&gt; t</b></p>
<p>Successor. <b>Targetint.succ x</b> is <b>Targetint.add x Targetint.one</b> .</p>

<p><i>val pred</i> : <b>t -&gt; t</b></p>
<p>Predecessor. <b>Targetint.pred x</b> is <b>Targetint.sub x Targetint.one</b> .</p>

<p><i>val abs</i> : <b>t -&gt; t</b></p>

<p><b>abs x</b> is the absolute value of <b>x</b> . On <b>min_int</b> this is <b>min_int</b> itself and thus remains negative.</p>

<p><i>val size</i> : <b>int</b></p>
<p>The size in bits of a target native integer.</p>

<p><i>val max_int</i> : <b>t</b></p>
<p>The greatest representable target integer, either 2^31 - 1 on a 32-bit platform, or 2^63 - 1 on a 64-bit platform.</p>

<p><i>val min_int</i> : <b>t</b></p>
<p>The smallest representable target integer, either -2^31 on a 32-bit platform, or -2^63 on a 64-bit platform.</p>

<p><i>val logand</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Bitwise logical and.</p>

<p><i>val logor</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Bitwise logical or.</p>

<p><i>val logxor</i> : <b>t -&gt; t -&gt; t</b></p>
<p>Bitwise logical exclusive or.</p>

<p><i>val lognot</i> : <b>t -&gt; t</b></p>
<p>Bitwise logical negation.</p>

<p><i>val shift_left</i> : <b>t -&gt; int -&gt; t</b></p>

<p><b>Targetint.shift_left x y</b> shifts <b>x</b> to the left by <b>y</b> bits. The result is unspecified if <b>y &lt; 0</b> or <b>y &gt;= bitsize</b> , where <b>bitsize</b> is <b>32</b> on a 32-bit platform and <b>64</b> on a 64-bit platform.</p>

<p><i>val shift_right</i> : <b>t -&gt; int -&gt; t</b></p>

<p><b>Targetint.shift_right x y</b> shifts <b>x</b> to the right by <b>y</b> bits. This is an arithmetic shift: the sign bit of <b>x</b> is replicated and inserted in the vacated bits. The result is unspecified if <b>y &lt; 0</b> or <b>y &gt;= bitsize</b> .</p>

<p><i>val shift_right_logical</i> : <b>t -&gt; int -&gt; t</b></p>

<p><b>Targetint.shift_right_logical x y</b> shifts <b>x</b> to the right by <b>y</b> bits. This is a logical shift: zeroes are inserted in the vacated bits regardless of the sign of <b>x</b> . The result is unspecified if <b>y &lt; 0</b> or <b>y &gt;= bitsize</b> .</p>

<p><i>val of_int</i> : <b>int -&gt; t</b></p>
<p>Convert the given integer (type <b>int</b> ) to a target integer (type <b>t</b> ), module the target word size.</p>

<p><i>val of_int_exn</i> : <b>int -&gt; t</b></p>
<p>Convert the given integer (type <b>int</b> ) to a target integer (type <b>t</b> ). Raises a fatal error if the conversion is not exact.</p>

<p><i>val to_int</i> : <b>t -&gt; int</b></p>
<p>Convert the given target integer (type <b>t</b> ) to an integer (type <b>int</b> ). The high-order bit is lost during the conversion.</p>

<p><i>val of_float</i> : <b>float -&gt; t</b></p>
<p>Convert the given floating-point number to a target integer, discarding the fractional part (truncate towards 0). The result of the conversion is undefined if, after truncation, the number is outside the range [ <b>Targetint.min_int</b> , <b>Targetint.max_int</b> ].</p>

<p><i>val to_float</i> : <b>t -&gt; float</b></p>
<p>Convert the given target integer to a floating-point number.</p>

<p><i>val of_int32</i> : <b>int32 -&gt; t</b></p>
<p>Convert the given 32-bit integer (type <b>int32</b> ) to a target integer.</p>

<p><i>val to_int32</i> : <b>t -&gt; int32</b></p>
<p>Convert the given target integer to a 32-bit integer (type <b>int32</b> ). On 64-bit platforms, the 64-bit native integer is taken modulo 2^32, i.e. the top 32 bits are lost. On 32-bit platforms, the conversion is exact.</p>

<p><i>val of_int64</i> : <b>int64 -&gt; t</b></p>
<p>Convert the given 64-bit integer (type <b>int64</b> ) to a target integer.</p>

<p><i>val to_int64</i> : <b>t -&gt; int64</b></p>
<p>Convert the given target integer to a 64-bit integer (type <b>int64</b> ).</p>

<p><i>val of_string</i> : <b>string -&gt; t</b></p>
<p>Convert the given string to a target integer. The string is read in decimal (by default) or in hexadecimal, octal or binary if the string begins with <b>0x</b> , <b>0o</b> or <b>0b</b> respectively. Raise <b>Failure &quot;int_of_string&quot;</b> if the given string is not a valid representation of an integer, or if the integer represented exceeds the range of integers representable in type <b>nativeint</b> .</p>

<p><i>val to_string</i> : <b>t -&gt; string</b></p>
<p>Return the string representation of its argument, in decimal.</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>The comparison function for target integers, with the same specification as <b>compare</b> . Along with the type <b>t</b> , this function <b>compare</b> allows the module <b>Targetint</b> to be passed as argument to the functors <b>Set.Make</b> and <b>Map.Make</b> .</p>

<p><i>val unsigned_compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>Same as <b>Targetint.compare</b> , except that arguments are interpreted as unsigned integers.</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>The equal function for target ints.</p>

<p><i>type repr</i> = <br/> | Int32 <b>of</b> <b>int32</b> <br/> | Int64 <b>of</b> <b>int64</b></p>

<p><i>val repr</i> : <b>t -&gt; repr</b></p>
<p>The concrete representation of a native integer.</p>

<p><i>val print</i> : <b>Format.formatter -&gt; t -&gt; unit</b></p>
<p>Print a target integer to a formatter.</p>
