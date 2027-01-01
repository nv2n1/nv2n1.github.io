---
title: "nvme_media_unit_stat_desc(2)"
name: "nvme_media_unit_stat_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_media_unit_stat_desc/"
description: "struct nvme_media_unit_stat_desc – Media Unit Status Descriptor"
---

<p>struct nvme_media_unit_stat_desc – Media Unit Status Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_media_unit_stat_desc {
__le16 muid;
__le16 domainid;
__le16 endgid;
__le16 nvmsetid;
__le16 cap_adj_fctr;
__u8 avl_spare;
__u8 percent_used;
__u8 mucs;
__u8 cio;
};</code></pre><h2>Members</h2>
<dl> 
<dt>muid</dt> 
<dd>Media Unit Identifier</dd> 
<dt>domainid</dt> 
<dd>Domain Identifier</dd> 
<dt>endgid</dt> 
<dd>Endurance Group Identifier</dd> 
<dt>nvmsetid</dt> 
<dd>NVM Set Identifier</dd> 
<dt>cap_adj_fctr</dt> 
<dd>Capacity Adjustment Factor</dd> 
<dt>avl_spare</dt> 
<dd>Available Spare</dd> 
<dt>percent_used</dt> 
<dd>Percentage Used</dd> 
<dt>mucs</dt> 
<dd>Number of Channels attached to media units</dd> 
<dt>cio</dt> 
<dd>Channel Identifiers Offset</dd>
</dl>
