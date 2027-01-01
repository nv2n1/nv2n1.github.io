---
title: "nvme_rotational_media_info_log(2)"
name: "nvme_rotational_media_info_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_rotational_media_info_log/"
description: "struct nvme_rotational_media_info_log – Rotational Media Information Log"
---

<p>struct nvme_rotational_media_info_log – Rotational Media Information Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_rotational_media_info_log {
__le16 endgid;
__le16 numa;
__le16 nrs;
__u8 rsvd6[2];
__le32 spinc;
__le32 fspinc;
__le32 ldc;
__le32 fldc;
__u8 rsvd24[488];
};</code></pre><h2>Members</h2>
<dl> 
<dt>endgid</dt> 
<dd>Endurance Group Identifier</dd> 
<dt>numa</dt> 
<dd>Number of Actuators</dd> 
<dt>nrs</dt> 
<dd>Nominal Rotational Speed</dd> 
<dt>rsvd6</dt> 
<dd>Reserved</dd> 
<dt>spinc</dt> 
<dd>Spinup Count</dd> 
<dt>fspinc</dt> 
<dd>Failed Spinup Count</dd> 
<dt>ldc</dt> 
<dd>Load Count</dd> 
<dt>fldc</dt> 
<dd>Failed Load Count</dd> 
<dt>rsvd24</dt> 
<dd>Reserved</dd>
</dl>
