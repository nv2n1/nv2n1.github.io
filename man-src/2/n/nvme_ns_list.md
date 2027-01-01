---
title: "nvme_ns_list(2)"
name: "nvme_ns_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_list/"
description: "struct nvme_ns_list – Namespace List"
---

<p>struct nvme_ns_list – Namespace List</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ns_list {
__le32 ns[NVME_ID_NS_LIST_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>ns</dt> 
<dd>Namespace Identifier</dd>
</dl>
