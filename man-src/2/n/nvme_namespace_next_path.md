---
title: "nvme_namespace_next_path(2)"
name: "nvme_namespace_next_path"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_namespace_next_path/"
description: "nvme_namespace_next_path – Next path iterator"
---

<p>nvme_namespace_next_path – Next path iterator</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_path_t nvme_namespace_next_path (nvme_ns_t ns , nvme_path_t p );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ns</dt> 
<dd>Namespace instance</dd> 
<dt>p</dt> 
<dd>Previous <i>nvme_path_t</i> object of an <i>ns</i> iterator</dd>
</dl> <h2>RETURN</h2>
<p>Next <i>nvme_path_t</i> object of an <i>ns</i> iterator</p>
