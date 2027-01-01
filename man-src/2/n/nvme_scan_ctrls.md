---
title: "nvme_scan_ctrls(2)"
name: "nvme_scan_ctrls"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_scan_ctrls/"
description: "nvme_scan_ctrls – Scan for controllers"
---

<p>nvme_scan_ctrls – Scan for controllers</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_scan_ctrls (struct dirent ***ctrls );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrls</dt> 
<dd>Pointer to array of dirents</dd>
</dl> <h2>RETURN</h2>
<p>number of entries in <i>ctrls</i></p>
