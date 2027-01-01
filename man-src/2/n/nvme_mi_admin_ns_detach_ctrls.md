---
title: "nvme_mi_admin_ns_detach_ctrls(2)"
name: "nvme_mi_admin_ns_detach_ctrls"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_ns_detach_ctrls/"
description: "nvme_mi_admin_ns_detach_ctrls – Detach namespace from controllers"
---

<p>nvme_mi_admin_ns_detach_ctrls – Detach namespace from controllers</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_ns_detach_ctrls (nvme_mi_ctrl_t ctrl , __u32 nsid , struct nvme_ctrl_list *ctrlist );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to send command to</dd> 
<dt>nsid</dt> 
<dd>Namespace ID to detach</dd> 
<dt>ctrlist</dt> 
<dd>Controller list to modify attachment state of nsid</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
