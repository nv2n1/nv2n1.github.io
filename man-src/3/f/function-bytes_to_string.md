---
title: "function::bytes_to_string(3)"
name: "function-bytes_to_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-bytes_to_string/"
description: "function::bytes_to_string – Human readable string for given bytes"
---

<p>function::bytes_to_string – Human readable string for given bytes</p> <h2>SYNOPSIS</h2>
<pre><code>    bytes_to_string:string(bytes:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>bytes</i></p>
<p>Number of bytes to translate.</p> <h2>DESCRIPTION</h2>
<p>Returns a string representing the number of bytes (up to 1024 bytes), the number of kilobytes (when less than 1024K) postfixed by 'K', the number of megabytes (when less than 1024M) postfixed by 'M' or the number of gigabytes postfixed by 'G'. If representing K, M or G, and the number is amount is less than 100, it includes a '.' plus the remainer. The returned string will be 5 characters wide (padding with whitespace at the front) unless negative or representing more than 9999G bytes.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::proc_mem</i>(3stap)</p>
