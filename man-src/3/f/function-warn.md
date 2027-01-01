---
title: "function::warn(3)"
name: "function-warn"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-warn/"
description: "function::warn – Send a line to the warning stream"
---

<p>function::warn – Send a line to the warning stream</p> <h2>SYNOPSIS</h2>
<pre><code>    warn(msg:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>msg</i></p>
<p>The formatted message string</p> <h2>DESCRIPTION</h2>
<p>This function sends a warning message immediately to staprun. It is also sent over the bulk transport (relayfs) if it is being used. If the last characater is not a newline, the one is added.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::logging</i>(3stap)</p>
