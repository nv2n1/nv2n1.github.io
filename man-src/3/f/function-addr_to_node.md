---
title: "function::addr_to_node(3)"
name: "function-addr_to_node"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-addr_to_node/"
description: "function::addr_to_node – Returns which node a given address belongs to within a NUMA system"
---

<p>function::addr_to_node – Returns which node a given address belongs to within a NUMA system</p> <h2>SYNOPSIS</h2>
<pre><code>    addr_to_node:long(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>the address of the faulting memory access</p> <h2>DESCRIPTION</h2>
<p>This function accepts an address, and returns the node that the given address belongs to in a NUMA system.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
