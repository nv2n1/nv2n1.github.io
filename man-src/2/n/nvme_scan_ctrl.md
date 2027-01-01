---
title: "nvme_scan_ctrl(2)"
name: "nvme_scan_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_scan_ctrl/"
description: "nvme_scan_ctrl – Scan on a controller"
---

<p>nvme_scan_ctrl – Scan on a controller</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ctrl_t nvme_scan_ctrl (nvme_root_t r , const char *name );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd>nvme_root_t object</dd> 
<dt>name</dt> 
<dd>Name of the controller</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Scans a controller with sysfs name <i>name</i> and add it to <i>r</i>.</p> <h2>RETURN</h2>
<p>nvme_ctrl_t object</p>
