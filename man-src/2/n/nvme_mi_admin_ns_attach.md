---
title: "nvme_mi_admin_ns_attach(2)"
name: "nvme_mi_admin_ns_attach"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_ns_attach/"
description: "nvme_mi_admin_ns_attach – Attach or detach namespace to controller(s)"
---

<p>nvme_mi_admin_ns_attach – Attach or detach namespace to controller(s)</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_ns_attach (nvme_mi_ctrl_t ctrl , struct nvme_ns_attach_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to send command to</dd> 
<dt>args</dt> 
<dd>Namespace Attach command arguments</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
