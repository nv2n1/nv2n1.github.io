---
title: "nvme_update_config(2)"
name: "nvme_update_config"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_update_config/"
description: "nvme_update_config – Update JSON configuration"
---

<p>nvme_update_config – Update JSON configuration</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_update_config (nvme_root_t r );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd>nvme_root_t object</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Updates the JSON configuration file with the contents of <i>r</i>.</p> <h2>RETURN</h2>
<p>0 on success, -1 on failure.</p>
