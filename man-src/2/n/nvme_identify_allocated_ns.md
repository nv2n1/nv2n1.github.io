---
title: "nvme_identify_allocated_ns(2)"
name: "nvme_identify_allocated_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_allocated_ns/"
description: "nvme_identify_allocated_ns – Same as nvme_identify_ns, but only for allocated namespaces"
---

<p>nvme_identify_allocated_ns – Same as nvme_identify_ns, but only for allocated namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_allocated_ns (int fd , __u32 nsid , struct nvme_id_ns *ns );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace to identify</dd> 
<dt>ns</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
