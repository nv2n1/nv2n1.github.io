---
title: "nvme_mi_msg_hdr(2)"
name: "nvme_mi_msg_hdr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_msg_hdr/"
description: "struct nvme_mi_msg_hdr – General MI message header."
---

<p>struct nvme_mi_msg_hdr – General MI message header.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_msg_hdr {
__u8 type;
__u8 nmp;
__u8 meb;
__u8 rsvd0;
};</code></pre><h2>Members</h2>
<dl> 
<dt>type</dt> 
<dd>MCTP message type, will always be NVME_MI_MSGTYPE_NVME</dd> 
<dt>nmp</dt> 
<dd>NVMe-MI message parameters (including MI message type)</dd> 
<dt>meb</dt> 
<dd>Management Endpoint Buffer flag; unused for libnvme-mi implementation</dd> 
<dt>rsvd0</dt> 
<dd>currently reserved</dd>
</dl> <h2>Description</h2>
<p>Wire format shared by both request and response messages, per NVMe-MI section 3.1. This is used for all message types, MI and Admin.</p>
