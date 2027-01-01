---
title: "nvme_scan_ctrl_namespaces(2)"
name: "nvme_scan_ctrl_namespaces"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_scan_ctrl_namespaces/"
description: "nvme_scan_ctrl_namespaces – Scan for namespaces in a controller"
---

<p>nvme_scan_ctrl_namespaces – Scan for namespaces in a controller</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_scan_ctrl_namespaces (nvme_ctrl_t c , struct dirent ***ns );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller to scan</dd> 
<dt>ns</dt> 
<dd>Pointer to array of dirents</dd>
</dl> <h2>RETURN</h2>
<p>number of entries in <i>ns</i></p>
