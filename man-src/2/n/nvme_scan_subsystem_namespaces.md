---
title: "nvme_scan_subsystem_namespaces(2)"
name: "nvme_scan_subsystem_namespaces"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_scan_subsystem_namespaces/"
description: "nvme_scan_subsystem_namespaces – Scan for namespaces in a subsystem"
---

<p>nvme_scan_subsystem_namespaces – Scan for namespaces in a subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_scan_subsystem_namespaces (nvme_subsystem_t s , struct dirent ***ns );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd>Subsystem to scan</dd> 
<dt>ns</dt> 
<dd>Pointer to array of dirents</dd>
</dl> <h2>RETURN</h2>
<p>number of entries in <i>ns</i></p>
