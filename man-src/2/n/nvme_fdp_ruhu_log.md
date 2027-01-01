---
title: "nvme_fdp_ruhu_log(2)"
name: "nvme_fdp_ruhu_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_ruhu_log/"
description: "struct nvme_fdp_ruhu_log – Reclaim Unit Handle Usage Log Page"
---

<p>struct nvme_fdp_ruhu_log – Reclaim Unit Handle Usage Log Page</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_ruhu_log {
__le16 nruh;
__u8 rsvd2[6];
struct nvme_fdp_ruhu_desc ruhus[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nruh</dt> 
<dd>Number of Reclaim Unit Handles</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>ruhus</dt> 
<dd>Reclaim Unit Handle Usage descriptors</dd>
</dl>
