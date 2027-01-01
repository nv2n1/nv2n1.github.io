---
title: "nvme_default_host(2)"
name: "nvme_default_host"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_default_host/"
description: "nvme_default_host – Initializes the default host"
---

<p>nvme_default_host – Initializes the default host</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_host_t nvme_default_host (nvme_root_t r );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd><i>nvme_root_t</i> object</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Initializes the default host object based on the hostnqn/hostid values returned by <b>nvme_host_get_ids</b> and attaches it to <i>r</i>.</p> <h2>RETURN</h2>
<p><i>nvme_host_t</i> object</p>
