---
title: "nvme_mi_init_ctrl(2)"
name: "nvme_mi_init_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_init_ctrl/"
description: "nvme_mi_init_ctrl – initialise a NVMe controller."
---

<p>nvme_mi_init_ctrl – initialise a NVMe controller.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_mi_ctrl_t nvme_mi_init_ctrl (nvme_mi_ep_t ep , __u16 ctrl_id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>Endpoint to create under</dd> 
<dt>ctrl_id</dt> 
<dd>ID of controller to initialize.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create a connection to a controller behind the endpoint specified in <i>ep</i>. Controller IDs may be queried from the endpoint through <i>nvme_mi_mi_read_mi_data_ctrl_list</i>.</p>
<p>See <i>nvme_mi_close_ctrl</i></p> <h2>RETURN</h2>
<p>New controller object, or NULL on failure.</p>
