---
title: "nvme_capacity_mgmt(2)"
name: "nvme_capacity_mgmt"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_capacity_mgmt/"
description: "nvme_capacity_mgmt – Capacity management command"
---

<p>nvme_capacity_mgmt – Capacity management command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_capacity_mgmt (struct nvme_capacity_mgmt_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_capacity_mgmt_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
