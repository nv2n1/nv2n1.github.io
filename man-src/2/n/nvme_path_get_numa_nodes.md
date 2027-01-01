---
title: "nvme_path_get_numa_nodes(2)"
name: "nvme_path_get_numa_nodes"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_path_get_numa_nodes/"
description: "nvme_path_get_numa_nodes – NUMA nodes of an nvme_path_t object"
---

<p>nvme_path_get_numa_nodes – NUMA nodes of an nvme_path_t object</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_path_get_numa_nodes (nvme_path_t p );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>p</dt> 
<dd><i>nvme_path_t</i> object</dd>
</dl> <h2>RETURN</h2>
<p>NUMA nodes associated to <i>p</i></p>
