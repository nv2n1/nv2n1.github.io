---
title: "nvmf_add_ctrl(2)"
name: "nvmf_add_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_add_ctrl/"
description: "nvmf_add_ctrl – Connect a controller and update topology"
---

<p>nvmf_add_ctrl – Connect a controller and update topology</p> <h2>SYNOPSIS</h2>
<pre><code>int nvmf_add_ctrl (nvme_host_t h , nvme_ctrl_t c , const struct nvme_fabrics_config *cfg );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd>Host to which the controller should be attached</dd> 
<dt>c</dt> 
<dd>Controller to be connected</dd> 
<dt>cfg</dt> 
<dd>Default configuration for the controller</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Issues a 'connect' command to the NVMe-oF controller and inserts <i>c</i> into the topology using <i>h</i> as parent. <i>c</i> must be initialized and not connected to the topology.</p> <h2>RETURN</h2>
<p>0 on success; on failure errno is set and -1 is returned.</p>
