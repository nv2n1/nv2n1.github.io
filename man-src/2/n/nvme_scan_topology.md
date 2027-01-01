---
title: "nvme_scan_topology(2)"
name: "nvme_scan_topology"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_scan_topology/"
description: "nvme_scan_topology – Scan NVMe topology and apply filter"
---

<p>nvme_scan_topology – Scan NVMe topology and apply filter</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_scan_topology (nvme_root_t r , nvme_scan_filter_t f , void *f_args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd>nvme_root_t object</dd> 
<dt>f</dt> 
<dd>filter to apply</dd> 
<dt>f_args</dt> 
<dd>user-specified argument to <i>f</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Scans the NVMe topology and filters out the resulting elements by applying <i>f</i>.</p> <h2>RETURN</h2>
<p>0 on success, -1 on failure with errno set.</p>
