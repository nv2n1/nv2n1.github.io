---
title: "function::returnval(3)"
name: "function-returnval"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-returnval/"
description: "function::returnval – Possible return value of probed function"
---

<p>function::returnval – Possible return value of probed function</p> <h2>SYNOPSIS</h2>
<pre><code>    returnval:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>Return the value of the register in which function values are typically returned. Can be used in probes where <b>$return</b> isn't available. This is only a guess of the actual return value and can be totally wrong. Normally only used in dwarfless probes.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::errno</i>(3stap)</p>
