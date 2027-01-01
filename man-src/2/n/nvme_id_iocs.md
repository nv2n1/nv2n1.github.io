---
title: "nvme_id_iocs(2)"
name: "nvme_id_iocs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_iocs/"
description: "struct nvme_id_iocs – NVMe Identify IO Command Set data structure"
---

<p>struct nvme_id_iocs – NVMe Identify IO Command Set data structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_iocs {
__le64 iocsc[512];
};</code></pre><h2>Members</h2>
<dl> 
<dt>iocsc</dt> 
<dd>List of supported IO Command Set Combination vectors</dd>
</dl>
