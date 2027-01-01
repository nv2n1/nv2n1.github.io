---
title: "nvme_ctrl_get_numa_node(2)"
name: "nvme_ctrl_get_numa_node"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_numa_node/"
description: "nvme_ctrl_get_numa_node – NUMA node of a controller"
---

<p>nvme_ctrl_get_numa_node – NUMA node of a controller</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ctrl_get_numa_node (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>RETURN</h2>
<p>String indicating the NUMA node</p>
