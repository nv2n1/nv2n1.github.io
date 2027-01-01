---
title: "nvme_identify_ctrl_list(2)"
name: "nvme_identify_ctrl_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_ctrl_list/"
description: "nvme_identify_ctrl_list – Retrieves identify controller list"
---

<p>nvme_identify_ctrl_list – Retrieves identify controller list</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_ctrl_list (int fd , __u16 cntid , struct nvme_ctrl_list *cntlist );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>cntid</dt> 
<dd>Starting CNTLID to return in the list</dd> 
<dt>cntlist</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Up to 2047 controller identifiers is returned containing a controller identifier greater than or equal to the controller identifier specified in <i>cntid</i>.</p>
<p>See <i>struct nvme_ctrl_list</i> for a definition of the structure returned.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
