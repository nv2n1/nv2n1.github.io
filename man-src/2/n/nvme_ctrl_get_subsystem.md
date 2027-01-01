---
title: "nvme_ctrl_get_subsystem(2)"
name: "nvme_ctrl_get_subsystem"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_subsystem/"
description: "nvme_ctrl_get_subsystem – Parent subsystem of a controller"
---

<p>nvme_ctrl_get_subsystem – Parent subsystem of a controller</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_subsystem_t nvme_ctrl_get_subsystem (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>RETURN</h2>
<p>Parent nvme_subsystem_t object</p>
