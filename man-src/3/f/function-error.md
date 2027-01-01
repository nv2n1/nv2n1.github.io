---
title: "function::error(3)"
name: "function-error"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-error/"
description: "function::error – Send an error message"
---

<p>function::error – Send an error message</p> <h2>SYNOPSIS</h2>
<pre><code>    error(msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>msg</i></p>
<p>The formatted message string</p> <h2>DESCRIPTION</h2>
<p>An implicit end-of-line is added. staprun prepends the string “ERROR:”. Sending an error message aborts the currently running probe. Depending on the MAXERRORS parameter, it may trigger an <b>exit</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::logging</i>(3stap)</p>
