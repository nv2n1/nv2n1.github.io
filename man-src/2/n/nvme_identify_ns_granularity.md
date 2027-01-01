---
title: "nvme_identify_ns_granularity(2)"
name: "nvme_identify_ns_granularity"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_ns_granularity/"
description: "nvme_identify_ns_granularity – Retrieves namespace granularity identification"
---

<p>nvme_identify_ns_granularity – Retrieves namespace granularity identification</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_ns_granularity (int fd , struct nvme_id_ns_granularity_list *gr_list );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>gr_list</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If the controller supports reporting of Namespace Granularity, then a Namespace Granularity List is returned to the host for up to sixteen namespace granularity descriptors</p>
<p>See <i>struct nvme_id_ns_granularity_list</i> for the definition of the returned structure.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
