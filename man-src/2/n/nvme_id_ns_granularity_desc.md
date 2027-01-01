---
title: "nvme_id_ns_granularity_desc(2)"
name: "nvme_id_ns_granularity_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns_granularity_desc/"
description: "struct nvme_id_ns_granularity_desc – Namespace Granularity Descriptor"
---

<p>struct nvme_id_ns_granularity_desc – Namespace Granularity Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_ns_granularity_desc {
__le64 nszegran;
__le64 ncapgran;
};</code></pre><h2>Members</h2>
<dl> 
<dt>nszegran</dt> 
<dd>Namespace Size Granularity</dd> 
<dt>ncapgran</dt> 
<dd>Namespace Capacity Granularity</dd>
</dl>
