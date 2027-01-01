---
title: "function::probe_type(3)"
name: "function-probe_type"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-probe_type/"
description: "function::probe_type – The low level probe handler type of the current probe."
---

<p>function::probe_type – The low level probe handler type of the current probe.</p> <h2>SYNOPSIS</h2>
<pre><code>    probe_type:string()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>Returns a short string describing the low level probe handler type for the current probe point. This is for informational purposes only. Depending on the low level probe handler different context functions can or cannot provide information about the current event (for example some probe handlers only trigger in user space and have no associated kernel context). High-level probes might map to the same or different low-level probes (depending on systemtap version and/or kernel used).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
