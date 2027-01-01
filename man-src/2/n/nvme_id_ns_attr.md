---
title: "nvme_id_ns_attr(2)"
name: "nvme_id_ns_attr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns_attr/"
description: "enum nvme_id_ns_attr – Specifies attributes of the namespace."
---

<p>enum nvme_id_ns_attr – Specifies attributes of the namespace.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ns_attr { NVME_NS_NSATTR_WRITE_PROTECTED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NS_NSATTR_WRITE_PROTECTED</dt> 
<dd>If set, then the namespace is currently write protected and all write access to the namespace shall fail.</dd>
</dl>
