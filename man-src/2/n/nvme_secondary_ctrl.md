---
title: "nvme_secondary_ctrl(2)"
name: "nvme_secondary_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_secondary_ctrl/"
description: "struct nvme_secondary_ctrl – Secondary Controller Entry"
---

<p>struct nvme_secondary_ctrl – Secondary Controller Entry</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_secondary_ctrl {
__le16 scid;
__le16 pcid;
__u8 scs;
__u8 rsvd5[3];
__le16 vfn;
__le16 nvq;
__le16 nvi;
__u8 rsvd14[18];
};</code></pre><h2>Members</h2>
<dl> 
<dt>scid</dt> 
<dd>Secondary Controller Identifier</dd> 
<dt>pcid</dt> 
<dd>Primary Controller Identifier</dd> 
<dt>scs</dt> 
<dd>Secondary Controller State</dd> 
<dt>rsvd5</dt> 
<dd>Reserved</dd> 
<dt>vfn</dt> 
<dd>Virtual Function Number</dd> 
<dt>nvq</dt> 
<dd>Number of VQ Flexible Resources Assigned</dd> 
<dt>nvi</dt> 
<dd>Number of VI Flexible Resources Assigned</dd> 
<dt>rsvd14</dt> 
<dd>Reserved</dd>
</dl>
