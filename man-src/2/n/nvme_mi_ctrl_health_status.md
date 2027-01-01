---
title: "nvme_mi_ctrl_health_status(2)"
name: "nvme_mi_ctrl_health_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_ctrl_health_status/"
description: "struct nvme_mi_ctrl_health_status – Controller Health Data Structure (CHDS)"
---

<p>struct nvme_mi_ctrl_health_status – Controller Health Data Structure (CHDS)</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_ctrl_health_status {
__le16 ctlid;
__le16 csts;
__le16 ctemp;
__u8 pdlu;
__u8 spare;
__u8 cwarn;
__u8 rsvd9[7];
};</code></pre><h2>Members</h2>
<dl> 
<dt>ctlid</dt> 
<dd>Controller Identifier</dd> 
<dt>csts</dt> 
<dd>Controller Status</dd> 
<dt>ctemp</dt> 
<dd>Composite Temperature</dd> 
<dt>pdlu</dt> 
<dd>Percentage Used</dd> 
<dt>spare</dt> 
<dd>Available Spare</dd> 
<dt>cwarn</dt> 
<dd>Critical Warning</dd> 
<dt>rsvd9</dt> 
<dd>Reserved</dd>
</dl>
