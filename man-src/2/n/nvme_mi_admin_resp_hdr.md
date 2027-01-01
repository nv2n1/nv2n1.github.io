---
title: "nvme_mi_admin_resp_hdr(2)"
name: "nvme_mi_admin_resp_hdr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_resp_hdr/"
description: "struct nvme_mi_admin_resp_hdr – Admin command response header."
---

<p>struct nvme_mi_admin_resp_hdr – Admin command response header.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_admin_resp_hdr {
struct nvme_mi_msg_hdr hdr;
__u8 status;
__u8 rsvd0[3];
__le32 cdw0, cdw1, cdw3;
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>Generic MI message header</dd> 
<dt>status</dt> 
<dd>Generic response code, non-zero on failure</dd> 
<dt>rsvd0</dt> 
<dd>Reserved</dd> 
<dt>cdw0</dt> 
<dd>Completion Queue Entry doubleword 0</dd> 
<dt>cdw1</dt> 
<dd>Completion Queue Entry doubleword 1</dd> 
<dt>cdw3</dt> 
<dd>Completion Queue Entry doubleword 3</dd>
</dl> <h2>Description</h2>
<p>This is the generic response format with the three doublewords of completion queue data, plus optional response data.</p>
