---
title: "nvme_identify_primary_ctrl(2)"
name: "nvme_identify_primary_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_primary_ctrl/"
description: "nvme_identify_primary_ctrl – Retrieve NVMe Primary Controller identification"
---

<p>nvme_identify_primary_ctrl – Retrieve NVMe Primary Controller identification</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_primary_ctrl (int fd , __u16 cntid , struct nvme_primary_ctrl_cap *cap );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>cntid</dt> 
<dd>Return controllers starting at this identifier</dd> 
<dt>cap</dt> 
<dd>User space destination buffer address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>See <i>struct nvme_primary_ctrl_cap</i> for the definition of the returned structure, <i>cap</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
