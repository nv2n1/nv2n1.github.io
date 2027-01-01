---
title: "nvme_primary_ctrl_cap(2)"
name: "nvme_primary_ctrl_cap"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_primary_ctrl_cap/"
description: "struct nvme_primary_ctrl_cap – Identify – Controller Capabilities Structure"
---

<p>struct nvme_primary_ctrl_cap – Identify - Controller Capabilities Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_primary_ctrl_cap {
__le16 cntlid;
__le16 portid;
__u8 crt;
__u8 rsvd5[27];
__le32 vqfrt;
__le32 vqrfa;
__le16 vqrfap;
__le16 vqprt;
__le16 vqfrsm;
__le16 vqgran;
__u8 rsvd48[16];
__le32 vifrt;
__le32 virfa;
__le16 virfap;
__le16 viprt;
__le16 vifrsm;
__le16 vigran;
__u8 rsvd80[4016];
};</code></pre><h2>Members</h2>
<dl> 
<dt>cntlid</dt> 
<dd>Controller Identifier</dd> 
<dt>portid</dt> 
<dd>Port Identifier</dd> 
<dt>crt</dt> 
<dd>Controller Resource Types</dd> 
<dt>rsvd5</dt> 
<dd>reserved</dd> 
<dt>vqfrt</dt> 
<dd>VQ Resources Flexible Total</dd> 
<dt>vqrfa</dt> 
<dd>VQ Resources Flexible Assigned</dd> 
<dt>vqrfap</dt> 
<dd>VQ Resources Flexible Allocated to Primary</dd> 
<dt>vqprt</dt> 
<dd>VQ Resources Private Total</dd> 
<dt>vqfrsm</dt> 
<dd>VQ Resources Flexible Secondary Maximum</dd> 
<dt>vqgran</dt> 
<dd>VQ Flexible Resource Preferred Granularity</dd> 
<dt>rsvd48</dt> 
<dd>reserved</dd> 
<dt>vifrt</dt> 
<dd>VI Resources Flexible Total</dd> 
<dt>virfa</dt> 
<dd>VI Resources Flexible Assigned</dd> 
<dt>virfap</dt> 
<dd>VI Resources Flexible Allocated to Primary</dd> 
<dt>viprt</dt> 
<dd>VI Resources Private Total</dd> 
<dt>vifrsm</dt> 
<dd>VI Resources Flexible Secondary Maximum</dd> 
<dt>vigran</dt> 
<dd>VI Flexible Resource Preferred Granularity</dd> 
<dt>rsvd80</dt> 
<dd>reserved</dd>
</dl>
