---
title: "function::rlimit_from_str(3)"
name: "function-rlimit_from_str"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-rlimit_from_str/"
description: "function::rlimit_from_str – Symbolic string associated with resource limit code"
---

<p>function::rlimit_from_str – Symbolic string associated with resource limit code</p> <h2>SYNOPSIS</h2>
<pre><code>    rlimit_from_str:long(lim_str:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>lim_str</i></p>
<p>The string representation of limit</p> <h2>DESCRIPTION</h2>
<p>This function returns the number associated with the given string, such as 0 for the string RLIMIT_CPU, or -1 for an out-of-range value.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::rlimit</i>(3stap)</p>
