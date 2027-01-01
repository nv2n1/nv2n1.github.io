---
title: "nvme_disconnect_ctrl(2)"
name: "nvme_disconnect_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_disconnect_ctrl/"
description: "nvme_disconnect_ctrl – Disconnect a controller"
---

<p>nvme_disconnect_ctrl – Disconnect a controller</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_disconnect_ctrl (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Issues a 'disconnect' fabrics command to <i>c</i></p> <h2>RETURN</h2>
<p>0 on success, -1 on failure.</p>
