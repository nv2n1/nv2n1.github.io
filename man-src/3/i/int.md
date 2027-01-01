---
title: "Int(3)"
name: "int"
section: "3"
letter: "i"
url: "/docs/linux/man/3-int/"
description: "Int – Integer values."
---

<p>Int – Integer values.</p> <h2>Module</h2>
<p>Module Int</p> <h2>Documentation</h2>
<p>Module <b>Int</b> <br/> : <b>sig end</b></p>

<p>Integer values.</p>
<p>Integers are <b>Sys.int_size</b> bits wide and use two's complement representation. All operations are taken modulo 2^ <b>Sys.int_size</b> . They do not fail on overflow.</p>

<p><b>Since</b> 4.08</p>

 <h3>Integers</h3>
<p><i>type t</i> = <b>int</b></p>

<p>The type for integer values.</p>

<p><i>val zero</i> : <b>int</b></p>

<p><b>zero</b> is the integer <b>0</b> .</p>

<p><i>val one</i> : <b>int</b></p>

<p><b>one</b> is the integer <b>1</b> .</p>

<p><i>val minus_one</i> : <b>int</b></p>

<p><b>minus_one</b> is the integer <b>-1</b> .</p>

<p><i>val neg</i> : <b>int -&gt; int</b></p>

<p><b>neg x</b> is <b>~-x</b> .</p>

<p><i>val add</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>add x y</b> is the addition <b>x + y</b> .</p>

<p><i>val sub</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>sub x y</b> is the subtraction <b>x - y</b> .</p>

<p><i>val mul</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>mul x y</b> is the multiplication <b>x * y</b> .</p>

<p><i>val div</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>div x y</b> is the division <b>x / y</b> . See <b>(/)</b> for details.</p>

<p><i>val rem</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>rem x y</b> is the remainder <b>x mod y</b> . See <b>(mod)</b> for details.</p>

<p><i>val succ</i> : <b>int -&gt; int</b></p>

<p><b>succ x</b> is <b>add x 1</b> .</p>

<p><i>val pred</i> : <b>int -&gt; int</b></p>

<p><b>pred x</b> is <b>sub x 1</b> .</p>

<p><i>val abs</i> : <b>int -&gt; int</b></p>

<p><b>abs x</b> is the absolute value of <b>x</b> . That is <b>x</b> if <b>x</b> is positive and <b>neg x</b> if <b>x</b> is negative. Warning. This may be negative if the argument is <b>Int.min_int</b> .</p>

<p><i>val max_int</i> : <b>int</b></p>

<p><b>max_int</b> is the greatest representable integer, <b>2</b> ^ <b>Sys.int_size - 1</b> <b>-1</b> .</p>

<p><i>val min_int</i> : <b>int</b></p>

<p><b>min_int</b> is the smallest representable integer, <b>-2</b> ^ <b>Sys.int_size - 1</b> .</p>

<p><i>val logand</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>logand x y</b> is the bitwise logical and of <b>x</b> and <b>y</b> .</p>

<p><i>val logor</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>logor x y</b> is the bitwise logical or of <b>x</b> and <b>y</b> .</p>

<p><i>val logxor</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>logxor x y</b> is the bitwise logical exclusive or of <b>x</b> and <b>y</b> .</p>

<p><i>val lognot</i> : <b>int -&gt; int</b></p>

<p><b>lognot x</b> is the bitwise logical negation of <b>x</b> .</p>

<p><i>val shift_left</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>shift_left x n</b> shifts <b>x</b> to the left by <b>n</b> bits. The result is unspecified if <b>n &lt; 0</b> or <b>n &gt;</b> <b>Sys.int_size</b> .</p>

<p><i>val shift_right</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>shift_right x n</b> shifts <b>x</b> to the right by <b>n</b> bits. This is an arithmetic shift: the sign bit of <b>x</b> is replicated and inserted in the vacated bits. The result is unspecified if <b>n &lt; 0</b> or <b>n &gt;</b> <b>Sys.int_size</b> .</p>

<p><i>val shift_right_logical</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>shift_right x n</b> shifts <b>x</b> to the right by <b>n</b> bits. This is a logical shift: zeroes are inserted in the vacated bits regardless of the sign of <b>x</b> . The result is unspecified if <b>n &lt; 0</b> or <b>n &gt;</b> <b>Sys.int_size</b> .</p>

 <h3>Predicates and comparisons</h3>
<p><i>val equal</i> : <b>int -&gt; int -&gt; bool</b></p>

<p><b>equal x y</b> is <b>true</b> if and only if <b>x = y</b> .</p>

<p><i>val compare</i> : <b>int -&gt; int -&gt; int</b></p>

<p><b>compare x y</b> is <b>compare</b> <b>x y</b> but more efficient.</p>

<p><i>val min</i> : <b>int -&gt; int -&gt; int</b></p>
<p>Return the smaller of the two arguments.</p>

<p><b>Since</b> 4.13</p>

<p><i>val max</i> : <b>int -&gt; int -&gt; int</b></p>
<p>Return the greater of the two arguments.</p>

<p><b>Since</b> 4.13</p>

 <h3>Converting</h3>
<p><i>val to_float</i> : <b>int -&gt; float</b></p>

<p><b>to_float x</b> is <b>x</b> as a floating point number.</p>

<p><i>val of_float</i> : <b>float -&gt; int</b></p>

<p><b>of_float x</b> truncates <b>x</b> to an integer. The result is unspecified if the argument is <b>nan</b> or falls outside the range of representable integers.</p>

<p><i>val to_string</i> : <b>int -&gt; string</b></p>

<p><b>to_string x</b> is the written representation of <b>x</b> in decimal.</p>

<p><i>val seeded_hash</i> : <b>int -&gt; int -&gt; int</b></p>
<p>A seeded hash function for ints, with the same output value as <b>Hashtbl.seeded_hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val hash</i> : <b>int -&gt; int</b></p>
<p>An unseeded hash function for ints, with the same output value as <b>Hashtbl.hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.Make</b> .</p>

<p><b>Since</b> 5.1</p>
