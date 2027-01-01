---
title: "nvme_ctrl_get_host_traddr(2)"
name: "nvme_ctrl_get_host_traddr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_host_traddr/"
description: "nvme_ctrl_get_host_traddr – Host transport address of a controller"
---

<p>nvme_ctrl_get_host_traddr – Host transport address of a controller</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ctrl_get_host_traddr (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>RETURN</h2>
<p>Host transport address of <i>c</i> (if present)</p>
