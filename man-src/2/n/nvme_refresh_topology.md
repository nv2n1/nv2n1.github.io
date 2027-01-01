---
title: "nvme_refresh_topology(2)"
name: "nvme_refresh_topology"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_refresh_topology/"
description: "nvme_refresh_topology – Refresh nvme_root_t object contents"
---

<p>nvme_refresh_topology – Refresh nvme_root_t object contents</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_refresh_topology (nvme_root_t r );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd>nvme_root_t object</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Removes all elements in <i>r</i> and rescans the existing topology.</p>
