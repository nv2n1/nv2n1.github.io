---
title: "nvme_nvmset_attr(2)"
name: "nvme_nvmset_attr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nvmset_attr/"
description: "struct nvme_nvmset_attr – NVM Set Attributes Entry"
---

<p>struct nvme_nvmset_attr – NVM Set Attributes Entry</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_nvmset_attr {
__le16 nvmsetid;
__le16 endgid;
__u8 rsvd4[4];
__le32 rr4kt;
__le32 ows;
__u8 tnvmsetcap[16];
__u8 unvmsetcap[16];
__u8 rsvd48[80];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nvmsetid</dt> 
<dd>NVM Set Identifier</dd> 
<dt>endgid</dt> 
<dd>Endurance Group Identifier</dd> 
<dt>rsvd4</dt> 
<dd>Reserved</dd> 
<dt>rr4kt</dt> 
<dd>Random 4 KiB Read Typical indicates the typical time to complete a 4 KiB random read in 100 nanosecond units when the NVM Set is in a Predictable Latency Mode Deterministic Window and there is 1 outstanding command per NVM Set.</dd> 
<dt>ows</dt> 
<dd>Optimal Write Size</dd> 
<dt>tnvmsetcap</dt> 
<dd>Total NVM Set Capacity</dd> 
<dt>unvmsetcap</dt> 
<dd>Unallocated NVM Set Capacity</dd> 
<dt>rsvd48</dt> 
<dd>Reserved</dd>
</dl>
