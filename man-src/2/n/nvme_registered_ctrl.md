---
title: "nvme_registered_ctrl(2)"
name: "nvme_registered_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_registered_ctrl/"
description: "struct nvme_registered_ctrl – Registered Controller Data Structure"
---

<p>struct nvme_registered_ctrl – Registered Controller Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_registered_ctrl {
__le16 cntlid;
__u8 rcsts;
__u8 rsvd3[5];
__le64 hostid;
__le64 rkey;
};</code></pre><h2>Members</h2>
<dl> 
<dt>cntlid</dt> 
<dd>Controller ID</dd> 
<dt>rcsts</dt> 
<dd>Reservation Status</dd> 
<dt>rsvd3</dt> 
<dd>Reserved</dd> 
<dt>hostid</dt> 
<dd>Host Identifier</dd> 
<dt>rkey</dt> 
<dd>Reservation Key</dd>
</dl>
