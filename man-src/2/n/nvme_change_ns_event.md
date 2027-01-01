---
title: "nvme_change_ns_event(2)"
name: "nvme_change_ns_event"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_change_ns_event/"
description: "struct nvme_change_ns_event – Change Namespace Event Data"
---

<p>struct nvme_change_ns_event – Change Namespace Event Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_change_ns_event {
__le32 nsmgt_cdw10;
__u8 rsvd4[4];
__le64 nsze;
__u8 rsvd16[8];
__le64 nscap;
__u8 flbas;
__u8 dps;
__u8 nmic;
__u8 rsvd35;
__le32 ana_grp_id;
__le16 nvmset_id;
__le16 rsvd42;
__le32 nsid;
};</code></pre><h2>Members</h2>
<dl> 
<dt>nsmgt_cdw10</dt> 
<dd>Namespace Management CDW10</dd> 
<dt>rsvd4</dt> 
<dd>Reserved</dd> 
<dt>nsze</dt> 
<dd>Namespace Size</dd> 
<dt>rsvd16</dt> 
<dd>Reserved</dd> 
<dt>nscap</dt> 
<dd>Namespace Capacity</dd> 
<dt>flbas</dt> 
<dd>Formatted LBA Size</dd> 
<dt>dps</dt> 
<dd>End-to-end Data Protection Type Settings</dd> 
<dt>nmic</dt> 
<dd>Namespace Multi-path I/O and Namespace Sharing Capabilities</dd> 
<dt>rsvd35</dt> 
<dd>Reserved</dd> 
<dt>ana_grp_id</dt> 
<dd>ANA Group Identifier</dd> 
<dt>nvmset_id</dt> 
<dd>NVM Set Identifier</dd> 
<dt>rsvd42</dt> 
<dd>Reserved</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd>
</dl>
