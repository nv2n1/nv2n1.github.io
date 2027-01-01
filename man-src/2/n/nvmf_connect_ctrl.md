---
title: "nvmf_connect_ctrl(2)"
name: "nvmf_connect_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_connect_ctrl/"
description: "nvmf_connect_ctrl – Connect a controller"
---

<p>nvmf_connect_ctrl – Connect a controller</p> <h2>SYNOPSIS</h2>
<pre><code>int nvmf_connect_ctrl (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller to be connected</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Issues a 'connect' command to the NVMe-oF controller. <i>c</i> must be initialized and not connected to the topology.</p> <h2>RETURN</h2>
<p>0 on success; on failure errno is set and -1 is returned.</p>
