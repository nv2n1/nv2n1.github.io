---
title: "function::fp_to_string(3)"
name: "function-fp_to_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-fp_to_string/"
description: "function::fp_to_string – Convert 64 bit floating point to string"
---

<p>function::fp_to_string – Convert 64 bit floating point to string</p> <h2>SYNOPSIS</h2>
<pre><code>    fp_to_string:string(infp:long,precision:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>infp</i></p>
<p>the 64 bit floating point stored in long</p>
<p><i>precision</i></p>
<p>number of digits after decimal point</p> <h2>DESCRIPTION</h2>
<p>Given a 64 bit floating point, which is stored in long, use the long value to initiate self-defined float64_t type, then apply the f64_to_i64 function to get the string representation.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::floatingpoint</i>(3stap)</p>
