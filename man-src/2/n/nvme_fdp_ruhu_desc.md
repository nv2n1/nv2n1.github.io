---
title: "nvme_fdp_ruhu_desc(2)"
name: "nvme_fdp_ruhu_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_ruhu_desc/"
description: "struct nvme_fdp_ruhu_desc – Reclaim Unit Handle Usage Descriptor"
---

<p>struct nvme_fdp_ruhu_desc – Reclaim Unit Handle Usage Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_ruhu_desc {
__u8 ruha;
__u8 rsvd1[7];
};</code></pre><h2>Members</h2>
<dl> 
<dt>ruha</dt> 
<dd>Reclaim Unit Handle Attributes (<i>enum nvme_fdp_ruha</i>)</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd>
</dl>
