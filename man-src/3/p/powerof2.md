---
title: "powerof2(3)"
name: "powerof2"
section: "3"
letter: "p"
url: "/docs/linux/man/3-powerof2/"
description: "powerof2 – test if a value is a power of 2"
---

<p>powerof2 – test if a value is a power of 2</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
int powerof2(x);</code></pre><h2>DESCRIPTION</h2>
<p>This macro returns true if <i>x</i> is a power of 2, and false otherwise.</p>
<p><b>0</b> is considered a power of 2. This can make sense considering wrapping of unsigned integers, and has interesting properties.</p> <h2>RETURN VALUE</h2>
<p>True or false, if <i>x</i> is a power of 2 or not, respectively.</p> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>CAVEATS</h2>
<p>The arguments may be evaluated more than once.</p>
<p>Because this macro is implemented using bitwise operations, some negative values can invoke undefined behavior. For example, the following invokes undefined behavior: <i>powerof2(INT_MIN);</i>. Call it only with unsigned types to be safe.</p> <h2>SEE ALSO</h2>
<p><b>stdc_bit_ceil</b>(3), <b>stdc_bit_floor</b>(3)</p>
