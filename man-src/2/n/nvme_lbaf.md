---
title: "nvme_lbaf(2)"
name: "nvme_lbaf"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lbaf/"
description: "struct nvme_lbaf – LBA Format Data Structure"
---

<p>struct nvme_lbaf – LBA Format Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lbaf {
__le16 ms;
__u8 ds;
__u8 rp;
};</code></pre><h2>Members</h2>
<dl> 
<dt>ms</dt> 
<dd>Metadata Size indicates the number of metadata bytes provided per LBA based on the LBA Data Size indicated.</dd> 
<dt>ds</dt> 
<dd>LBA Data Size indicates the LBA data size supported, reported as a power of two.</dd> 
<dt>rp</dt> 
<dd>Relative Performance, see <i>enum nvme_lbaf_rp</i>.</dd>
</dl>
