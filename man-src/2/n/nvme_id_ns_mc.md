---
title: "nvme_id_ns_mc(2)"
name: "nvme_id_ns_mc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns_mc/"
description: "enum nvme_id_ns_mc – This field indicates the capabilities for metadata."
---

<p>enum nvme_id_ns_mc – This field indicates the capabilities for metadata.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ns_mc { NVME_NS_MC_EXTENDED , NVME_NS_MC_SEPARATE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_MC_EXTENDED</dt> 
<dd>If set, indicates the namespace supports the metadata being transferred as part of a separate buffer that is specified in the Metadata Pointer.</dd> 
<dt>NVME_NS_MC_SEPARATE</dt> 
<dd>If set, indicates that the namespace supports the metadata being transferred as part of an extended data LBA.</dd>
</dl>
