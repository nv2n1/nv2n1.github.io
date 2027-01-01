---
title: "function::fp_to_long(3)"
name: "function-fp_to_long"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-fp_to_long/"
description: "function::fp_to_long – Convert fp to int64"
---

<p>function::fp_to_long – Convert fp to int64</p> <h2>SYNOPSIS</h2>
<pre><code>    fp_to_long:long(infp:long,roundingMode:long,exact:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>infp</i></p>
<p>the 64 bit floating point stored in long</p>
<p><i>roundingMode</i></p>
<p>through 0-6, which are round to nearest even, minMag, min, max, near maxMag and round to odd</p>
<p><i>exact</i></p>
<p>the boolean value, if exact is 1 than raising inexact exception, otherwise ignore the exception.</p> <h2>DESCRIPTION</h2>
<p>Given a 64 bit floating point, which is stored in long, use the long value to initiate self-defined float64_t type, then apply the f64_to_i64 function to get the string representation.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::floatingpoint</i>(3stap)</p>
