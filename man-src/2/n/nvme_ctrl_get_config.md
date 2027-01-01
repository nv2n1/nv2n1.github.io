---
title: "nvme_ctrl_get_config(2)"
name: "nvme_ctrl_get_config"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_config/"
description: "nvme_ctrl_get_config – Fabrics configuration of a controller"
---

<p>nvme_ctrl_get_config – Fabrics configuration of a controller</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fabrics_config * nvme_ctrl_get_config (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>RETURN</h2>
<p>Fabrics configuration of <i>c</i></p>
