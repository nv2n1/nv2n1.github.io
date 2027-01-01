---
title: "nvme_ctrl_get_trsvcid(2)"
name: "nvme_ctrl_get_trsvcid"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_trsvcid/"
description: "nvme_ctrl_get_trsvcid – Transport service identifier of a controller"
---

<p>nvme_ctrl_get_trsvcid – Transport service identifier of a controller</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ctrl_get_trsvcid (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>RETURN</h2>
<p>Transport service identifier of <i>c</i> (if present)</p>
