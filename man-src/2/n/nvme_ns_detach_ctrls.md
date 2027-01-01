---
title: "nvme_ns_detach_ctrls(2)"
name: "nvme_ns_detach_ctrls"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_detach_ctrls/"
description: "nvme_ns_detach_ctrls – Detach namespace from controllers"
---

<p>nvme_ns_detach_ctrls – Detach namespace from controllers</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_detach_ctrls (int fd , __u32 nsid , struct nvme_ctrl_list *ctrlist );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID to detach</dd> 
<dt>ctrlist</dt> 
<dd>Controller list to modify attachment state of nsid</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
