---
title: "nvme_id_ctrl_ofcs(2)"
name: "nvme_id_ctrl_ofcs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_ofcs/"
description: "enum nvme_id_ctrl_ofcs – Indicate whether the controller supports optional fabric commands."
---

<p>enum nvme_id_ctrl_ofcs – Indicate whether the controller supports optional fabric commands.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_ofcs { NVME_CTRL_OFCS_DISCONNECT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_OFCS_DISCONNECT</dt> 
<dd>If set, then the controller supports the Disconnect command and deletion of individual I/O Queues.</dd>
</dl>
