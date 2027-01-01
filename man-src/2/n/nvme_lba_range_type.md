---
title: "nvme_lba_range_type(2)"
name: "nvme_lba_range_type"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lba_range_type/"
description: "struct nvme_lba_range_type – LBA Range Type"
---

<p>struct nvme_lba_range_type – LBA Range Type</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lba_range_type {
struct nvme_lba_range_type_entry entry[NVME_FEAT_LBA_RANGE_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>entry</dt> 
<dd>LBA range type entry. See <i>struct</i> nvme_lba_range_type_entry</dd>
</dl>
