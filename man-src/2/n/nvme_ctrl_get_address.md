---
title: "nvme_ctrl_get_address(2)"
name: "nvme_ctrl_get_address"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_address/"
description: "nvme_ctrl_get_address – Address string of a controller"
---

<p>nvme_ctrl_get_address – Address string of a controller</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ctrl_get_address (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>RETURN</h2>
<p>NVMe-over-Fabrics address string of <i>c</i> or empty string of no address is present.</p>
