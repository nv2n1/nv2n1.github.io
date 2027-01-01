---
title: "nvme_zns_identify_ns(2)"
name: "nvme_zns_identify_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_identify_ns/"
description: "nvme_zns_identify_ns – ZNS identify namespace data"
---

<p>nvme_zns_identify_ns – ZNS identify namespace data</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_zns_identify_ns (int fd , __u32 nsid , struct nvme_zns_id_ns *data );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace to identify</dd> 
<dt>data</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
