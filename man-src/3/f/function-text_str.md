---
title: "function::text_str(3)"
name: "function-text_str"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-text_str/"
description: "function::text_str – Escape any non-printable chars in a string"
---

<p>function::text_str – Escape any non-printable chars in a string</p> <h2>SYNOPSIS</h2>
<pre><code>    text_str:string(input:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>input</i></p>
<p>the string to escape</p> <h2>DESCRIPTION</h2>
<p>This function accepts a string argument, and any ASCII characters that are not printable are replaced by the corresponding escape sequence in the returned string.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::string</i>(3stap)</p>
