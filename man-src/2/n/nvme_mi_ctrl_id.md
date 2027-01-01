---
title: "nvme_mi_ctrl_id(2)"
name: "nvme_mi_ctrl_id"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_ctrl_id/"
description: "nvme_mi_ctrl_id – get the ID of a controller"
---

<p>nvme_mi_ctrl_id – get the ID of a controller</p> <h2>SYNOPSIS</h2>
<pre><code>__u16 nvme_mi_ctrl_id (nvme_mi_ctrl_t ctrl );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>controller to query</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the ID of the controller, as defined by hardware, and available in the Identify (Controller List) data. This is the value passed to <i>nvme_mi_init_ctrl</i>, but may have been created internally via <i>nvme_mi_scan_ep</i>.</p> <h2>RETURN</h2>
<p>the (locally-stored) ID of this controller.</p>
