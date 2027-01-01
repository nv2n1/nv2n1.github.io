---
title: "nvme_scan_ctrl_namespace_paths(2)"
name: "nvme_scan_ctrl_namespace_paths"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_scan_ctrl_namespace_paths/"
description: "nvme_scan_ctrl_namespace_paths – Scan for namespace paths in a controller"
---

<p>nvme_scan_ctrl_namespace_paths – Scan for namespace paths in a controller</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_scan_ctrl_namespace_paths (nvme_ctrl_t c , struct dirent ***paths );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller to scan</dd> 
<dt>paths</dt> 
<dd>Pointer to array of dirents</dd>
</dl> <h2>RETURN</h2>
<p>number of entries in <i>paths</i></p>
