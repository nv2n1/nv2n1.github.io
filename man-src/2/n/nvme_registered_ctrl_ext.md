---
title: "nvme_registered_ctrl_ext(2)"
name: "nvme_registered_ctrl_ext"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_registered_ctrl_ext/"
description: "struct nvme_registered_ctrl_ext – Registered Controller Extended Data Structure"
---

<p>struct nvme_registered_ctrl_ext – Registered Controller Extended Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_registered_ctrl_ext {
__le16 cntlid;
__u8 rcsts;
__u8 rsvd3[5];
__le64 rkey;
__u8 hostid[16];
__u8 rsvd32[32];
};</code></pre><h2>Members</h2>
<dl> 
<dt>cntlid</dt> 
<dd>Controller ID</dd> 
<dt>rcsts</dt> 
<dd>Reservation Status</dd> 
<dt>rsvd3</dt> 
<dd>Reserved</dd> 
<dt>rkey</dt> 
<dd>Reservation Key</dd> 
<dt>hostid</dt> 
<dd>Host Identifier</dd> 
<dt>rsvd32</dt> 
<dd>Reserved</dd>
</dl>
