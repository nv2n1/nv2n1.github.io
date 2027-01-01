---
title: "function::caller(3)"
name: "function-caller"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-caller/"
description: "function::caller – Return name and address of calling function"
---

<p>function::caller – Return name and address of calling function</p> <h2>SYNOPSIS</h2>
<pre><code>    caller:string()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the address and name of the calling function. This is equivalent to calling: sprintf(“<b>s</b> 0x<b>x</b>”, symname(<b>caller_addr</b>), <b>caller_addr</b>)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context-caller</i>(3stap)</p>
