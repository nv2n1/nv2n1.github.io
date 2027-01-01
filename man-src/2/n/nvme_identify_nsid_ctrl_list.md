---
title: "nvme_identify_nsid_ctrl_list(2)"
name: "nvme_identify_nsid_ctrl_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_nsid_ctrl_list/"
description: "nvme_identify_nsid_ctrl_list – Retrieves controller list attached to an nsid"
---

<p>nvme_identify_nsid_ctrl_list – Retrieves controller list attached to an nsid</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_identify_nsid_ctrl_list (int fd , __u32 nsid , __u16 cntid , struct nvme_ctrl_list *cntlist );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Return controllers that are attached to this nsid</dd> 
<dt>cntid</dt> 
<dd>Starting CNTLID to return in the list</dd> 
<dt>cntlist</dt> 
<dd>User space destination address to transfer the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Up to 2047 controller identifiers are returned containing a controller identifier greater than or equal to the controller identifier specified in <i>cntid</i> attached to <i>nsid</i>.</p>
<p>See <i>struct nvme_ctrl_list</i> for a definition of the structure returned.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1</p>
