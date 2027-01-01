---
title: "nvme_mgmt_addr_desc(2)"
name: "nvme_mgmt_addr_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mgmt_addr_desc/"
description: "struct nvme_mgmt_addr_desc – Management Address Descriptor"
---

<p>struct nvme_mgmt_addr_desc – Management Address Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mgmt_addr_desc {
__u8 mat;
__u8 rsvd1[3];
__u8 madrs[508];
};</code></pre><h2>Members</h2>
<dl> 
<dt>mat</dt> 
<dd>Management Address Type</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>madrs</dt> 
<dd>Management Address</dd>
</dl>
