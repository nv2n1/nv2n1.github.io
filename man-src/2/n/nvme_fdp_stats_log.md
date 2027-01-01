---
title: "nvme_fdp_stats_log(2)"
name: "nvme_fdp_stats_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_stats_log/"
description: "struct nvme_fdp_stats_log – FDP Statistics Log Page"
---

<p>struct nvme_fdp_stats_log – FDP Statistics Log Page</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_stats_log {
__u8 hbmw[16];
__u8 mbmw[16];
__u8 mbe[16];
__u8 rsvd48[16];
};</code></pre><h2>Members</h2>
<dl> 
<dt>hbmw</dt> 
<dd>Host Bytes with Metadata Written</dd> 
<dt>mbmw</dt> 
<dd>Media Bytes with Metadata Written</dd> 
<dt>mbe</dt> 
<dd>Media Bytes Erased</dd> 
<dt>rsvd48</dt> 
<dd>Reserved</dd>
</dl>
