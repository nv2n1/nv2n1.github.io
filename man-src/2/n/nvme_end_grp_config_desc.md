---
title: "nvme_end_grp_config_desc(2)"
name: "nvme_end_grp_config_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_end_grp_config_desc/"
description: "struct nvme_end_grp_config_desc – Endurance Group Configuration Descriptor"
---

<p>struct nvme_end_grp_config_desc – Endurance Group Configuration Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_end_grp_config_desc {
__le16 endgid;
__le16 cap_adj_factor;
__u8 rsvd4[12];
__u8 tegcap[16];
__u8 segcap[16];
__u8 end_est[16];
__u8 rsvd64[16];
__le16 egsets;
__le16 nvmsetid[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>endgid</dt> 
<dd>Endurance Group Identifier</dd> 
<dt>cap_adj_factor</dt> 
<dd>Capacity Adjustment Factor</dd> 
<dt>rsvd4</dt> 
<dd>Reserved</dd> 
<dt>tegcap</dt> 
<dd>Total Endurance Group Capacity</dd> 
<dt>segcap</dt> 
<dd>Spare Endurance Group Capacity</dd> 
<dt>end_est</dt> 
<dd>Endurance Estimate</dd> 
<dt>rsvd64</dt> 
<dd>Reserved</dd> 
<dt>egsets</dt> 
<dd>Number of NVM Sets</dd> 
<dt>nvmsetid</dt> 
<dd>NVM Set Identifier</dd>
</dl>
