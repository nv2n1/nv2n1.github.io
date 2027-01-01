---
title: "nvme_nd_ns_fpi(2)"
name: "nvme_nd_ns_fpi"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nd_ns_fpi/"
description: "enum nvme_nd_ns_fpi – If a format operation is in progress, this field indicates the percentage of the namespace that remains to be formatted."
---

<p>enum nvme_nd_ns_fpi – If a format operation is in progress, this field indicates the percentage of the namespace that remains to be formatted.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_nd_ns_fpi { NVME_NS_FPI_REMAINING , NVME_NS_FPI_SUPPORTED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_FPI_REMAINING</dt> 
<dd>Mask to get the format percent remaining value</dd> 
<dt>NVME_NS_FPI_SUPPORTED</dt> 
<dd>If set, indicates that the namespace supports the Format Progress Indicator defined for the field.</dd>
</dl>
