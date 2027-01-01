---
title: "nvme_scan_namespace(2)"
name: "nvme_scan_namespace"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_scan_namespace/"
description: "nvme_scan_namespace – scan namespace based on sysfs name"
---

<p>nvme_scan_namespace – scan namespace based on sysfs name</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ns_t nvme_scan_namespace (const char *name );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>name</dt> 
<dd>sysfs name of the namespace to scan</dd>
</dl> <h2>RETURN</h2>
<p>nvme_ns_t object or NULL if not found.</p>
