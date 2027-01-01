---
title: "nvme_scan_ns_head_paths(2)"
name: "nvme_scan_ns_head_paths"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_scan_ns_head_paths/"
description: "nvme_scan_ns_head_paths – Scan for namespace paths"
---

<p>nvme_scan_ns_head_paths – Scan for namespace paths</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_scan_ns_head_paths (nvme_ns_head_t head , struct dirent ***paths );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>head</dt> 
<dd>Namespace head node to scan</dd> 
<dt>paths</dt> 
<dd>Pointer to array of dirents</dd>
</dl> <h2>RETURN</h2>
<p>number of entries in <i>ents</i></p>
