---
title: "rte_cman_mode(3)"
name: "rte_cman_mode"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cman_mode/"
description: "rte_cman.h"
---

<p>rte_cman.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bitops.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_cman_red_params</p><h3>Enumerations</h3><p>enum rte_cman_mode { RTE_CMAN_RED = RTE_BIT32(0) }</p><h2>Detailed Description</h2>
<p>Congestion management related parameters for DPDK.</p>
<p>Definition in file <b>rte_cman.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_cman_mode</b></h3>
<p>Congestion management modes</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_CMAN_RED </i></b></dt> 
<dd>Congestion based on Random Early Detection.  </dd>
</dl>
<p>https://en.wikipedia.org/wiki/Random_early_detection http://www.aciri.org/floyd/papers/red/red.html</p>
<p><b>See also</b></p>
<p>struct <b>rte_cman_red_params</b></p>
<p>Definition at line <b>16</b> of file <b>rte_cman.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
