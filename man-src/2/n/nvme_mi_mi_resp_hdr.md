---
title: "nvme_mi_mi_resp_hdr(2)"
name: "nvme_mi_mi_resp_hdr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_mi_resp_hdr/"
description: "struct nvme_mi_mi_resp_hdr – MI response message header."
---

<p>struct nvme_mi_mi_resp_hdr – MI response message header.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_mi_resp_hdr {
struct nvme_mi_msg_hdr hdr;
__u8 status;
__u8 nmresp[3];
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>generic MI message header</dd> 
<dt>status</dt> 
<dd>generic response status from command; non-zero on failure.</dd> 
<dt>nmresp</dt> 
<dd>NVMe Management Response: command-type-specific response data</dd>
</dl> <h2>Description</h2>
<p>Wire format for MI response message header, defined in section 5 of NVMe-MI.</p>
