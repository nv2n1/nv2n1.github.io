---
title: "nvme_scan_subsystems(2)"
name: "nvme_scan_subsystems"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_scan_subsystems/"
description: "nvme_scan_subsystems – Scan for subsystems"
---

<p>nvme_scan_subsystems – Scan for subsystems</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_scan_subsystems (struct dirent ***subsys );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>subsys</dt> 
<dd>Pointer to array of dirents</dd>
</dl> <h2>RETURN</h2>
<p>number of entries in <i>subsys</i></p>
