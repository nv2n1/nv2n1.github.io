---
title: "nvme_id_independent_id_ns(2)"
name: "nvme_id_independent_id_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_independent_id_ns/"
description: "struct nvme_id_independent_id_ns – Identify – I/O Command Set Independent Identify Namespace Data Structure"
---

<p>struct nvme_id_independent_id_ns – Identify - I/O Command Set Independent Identify Namespace Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_independent_id_ns {
__u8 nsfeat;
__u8 nmic;
__u8 rescap;
__u8 fpi;
__le32 anagrpid;
__u8 nsattr;
__u8 rsvd9;
__le16 nvmsetid;
__le16 endgid;
__u8 nstat;
__u8 kpios;
__le16 maxkt;
__u8 rsvd18[2];
__le32 rgrpid;
__u8 rsvd24[4072];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nsfeat</dt> 
<dd>common namespace features</dd> 
<dt>nmic</dt> 
<dd>Namespace Multi-path I/O and Namespace Sharing Capabilities</dd> 
<dt>rescap</dt> 
<dd>Reservation Capabilities</dd> 
<dt>fpi</dt> 
<dd>Format Progress Indicator</dd> 
<dt>anagrpid</dt> 
<dd>ANA Group Identifier</dd> 
<dt>nsattr</dt> 
<dd>Namespace Attributes</dd> 
<dt>rsvd9</dt> 
<dd>reserved</dd> 
<dt>nvmsetid</dt> 
<dd>NVM Set Identifier</dd> 
<dt>endgid</dt> 
<dd>Endurance Group Identifier</dd> 
<dt>nstat</dt> 
<dd>Namespace Status</dd> 
<dt>kpios</dt> 
<dd>Key Per I/O Status</dd> 
<dt>maxkt</dt> 
<dd>Maximum Key Tag</dd> 
<dt>rsvd18</dt> 
<dd>Reserved</dd> 
<dt>rgrpid</dt> 
<dd>Reachability Group Identifier</dd> 
<dt>rsvd24</dt> 
<dd>Reserved</dd>
</dl>
