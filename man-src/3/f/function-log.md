---
title: "function::log(3)"
name: "function-log"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-log/"
description: "function::log – Send a line to the common trace buffer"
---

<p>function::log – Send a line to the common trace buffer</p> <h2>SYNOPSIS</h2>
<pre><code>    log(msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>msg</i></p>
<p>The formatted message string</p> <h2>DESCRIPTION</h2>
<p>This function logs data. log sends the message immediately to staprun and to the bulk transport (relayfs) if it is being used. If the last character given is not a newline, then one is added. This function is not as efficient as printf and should be used only for urgent messages.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::logging</i>(3stap)</p>
