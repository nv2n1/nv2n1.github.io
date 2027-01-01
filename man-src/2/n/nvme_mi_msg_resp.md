---
title: "nvme_mi_msg_resp(2)"
name: "nvme_mi_msg_resp"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_msg_resp/"
description: "struct nvme_mi_msg_resp – Generic response type."
---

<p>struct nvme_mi_msg_resp – Generic response type.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_msg_resp {
struct nvme_mi_msg_hdr hdr;
__u8 status;
__u8 rsvd0[3];
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>the general request/response message header</dd> 
<dt>status</dt> 
<dd>response status value (see <i>enum nvme_mi_resp_status</i>)</dd> 
<dt>rsvd0</dt> 
<dd>reserved data, may be defined by specific response</dd>
</dl> <h2>Description</h2>
<p>Every response will start with one of these; command-specific responses will define parts of the reserved data, and may add further fields.</p>
