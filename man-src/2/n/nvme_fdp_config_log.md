---
title: "nvme_fdp_config_log(2)"
name: "nvme_fdp_config_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_config_log/"
description: "struct nvme_fdp_config_log – FDP Configurations Log Page"
---

<p>struct nvme_fdp_config_log – FDP Configurations Log Page</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_config_log {
__le16 n;
__u8 version;
__u8 rsvd3;
__le32 size;
__u8 rsvd8[8];
struct nvme_fdp_config_desc configs[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>n</dt> 
<dd>Number of FDP Configurations</dd> 
<dt>version</dt> 
<dd>Log page version</dd> 
<dt>rsvd3</dt> 
<dd>Reserved</dd> 
<dt>size</dt> 
<dd>Log page size in bytes</dd> 
<dt>rsvd8</dt> 
<dd>Reserved</dd> 
<dt>configs</dt> 
<dd>FDP Configuration descriptors (<i>struct nvme_fdp_config_desc</i>)</dd>
</dl>
