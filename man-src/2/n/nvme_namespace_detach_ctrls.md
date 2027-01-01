---
title: "nvme_namespace_detach_ctrls(2)"
name: "nvme_namespace_detach_ctrls"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_namespace_detach_ctrls/"
description: "nvme_namespace_detach_ctrls – Detach namespace from controller(s)"
---

<p>nvme_namespace_detach_ctrls – Detach namespace from controller(s)</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_namespace_detach_ctrls (int fd , __u32 nsid , __u16 num_ctrls , __u16 *ctrlist );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace ID to detach</dd> 
<dt>num_ctrls</dt> 
<dd>Number of controllers in ctrlist</dd> 
<dt>ctrlist</dt> 
<dd>List of controller IDs to perform the detach action</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
