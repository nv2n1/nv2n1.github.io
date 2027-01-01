---
title: "nvme_id_ns_nmic(2)"
name: "nvme_id_ns_nmic"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns_nmic/"
description: "enum nvme_id_ns_nmic – This field specifies multi-path I/O and namespace sharing capabilities of the namespace."
---

<p>enum nvme_id_ns_nmic – This field specifies multi-path I/O and namespace sharing capabilities of the namespace.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ns_nmic { NVME_NS_NMIC_SHARED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_NMIC_SHARED</dt> 
<dd>If set, then the namespace may be attached to two or more controllers in the NVM subsystem concurrently</dd>
</dl>
