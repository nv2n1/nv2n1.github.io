---
title: "nvme_id_ctrl_fcatt(2)"
name: "nvme_id_ctrl_fcatt"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_fcatt/"
description: "enum nvme_id_ctrl_fcatt – This field indicates attributes of the controller that are specific to NVMe over Fabrics."
---

<p>enum nvme_id_ctrl_fcatt – This field indicates attributes of the controller that are specific to NVMe over Fabrics.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_fcatt { NVME_CTRL_FCATT_DYNAMIC</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_FCATT_DYNAMIC</dt> 
<dd>If cleared, then the NVM subsystem uses a dynamic controller model. If set, then the NVM subsystem uses a static controller model.</dd>
</dl>
