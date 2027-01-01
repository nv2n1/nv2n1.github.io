---
title: "function::pages_to_string(3)"
name: "function-pages_to_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-pages_to_string/"
description: "function::pages_to_string – Turns pages into a human readable string"
---

<p>function::pages_to_string – Turns pages into a human readable string</p> <h2>SYNOPSIS</h2>
<pre><code>    pages_to_string:string(pages:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>pages</i></p>
<p>Number of pages to translate.</p> <h2>DESCRIPTION</h2>
<p>Multiplies pages by <b>page_size</b> to get the number of bytes and returns the result of <b>bytes_to_string</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::proc_mem</i>(3stap)</p>
