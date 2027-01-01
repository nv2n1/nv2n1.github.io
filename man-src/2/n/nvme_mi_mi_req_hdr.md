---
title: "nvme_mi_mi_req_hdr(2)"
name: "nvme_mi_mi_req_hdr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_mi_req_hdr/"
description: "struct nvme_mi_mi_req_hdr – MI request message header."
---

<p>struct nvme_mi_mi_req_hdr – MI request message header.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_mi_req_hdr {
struct nvme_mi_msg_hdr hdr;
__u8 opcode;
__u8 rsvd0[3];
__le32 cdw0, cdw1;
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>generic MI message header</dd> 
<dt>opcode</dt> 
<dd>opcode (OPC) for the specific MI command</dd> 
<dt>rsvd0</dt> 
<dd>reserved bytes</dd> 
<dt>cdw0</dt> 
<dd>Management Request Doubleword 0 - command specific usage</dd> 
<dt>cdw1</dt> 
<dd>Management Request Doubleword 1 - command specific usage</dd>
</dl> <h2>Description</h2>
<p>Wire format for MI request message headers, defined in section 5 of NVMe-MI.</p>
