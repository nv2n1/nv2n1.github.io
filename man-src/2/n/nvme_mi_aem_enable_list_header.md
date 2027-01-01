---
title: "nvme_mi_aem_enable_list_header(2)"
name: "nvme_mi_aem_enable_list_header"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_enable_list_header/"
description: "struct nvme_mi_aem_enable_list_header – AE Enable list header"
---

<p>struct nvme_mi_aem_enable_list_header – AE Enable list header</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_aem_enable_list_header {
__u8 numaee;
__u8 aeelver;
__le16 aeetl;
__u8 aeelhl;
};</code></pre><h2>Members</h2>
<dl> 
<dt>numaee</dt> 
<dd>Number of AE enable items following the header</dd> 
<dt>aeelver</dt> 
<dd>Version of the AE enable list (zero)</dd> 
<dt>aeetl</dt> 
<dd>Total length of the AE enable list including header and items</dd> 
<dt>aeelhl</dt> 
<dd>Header length of this header (5)</dd>
</dl>
