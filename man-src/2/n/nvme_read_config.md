---
title: "nvme_read_config(2)"
name: "nvme_read_config"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_read_config/"
description: "nvme_read_config – Read NVMe JSON configuration file"
---

<p>nvme_read_config – Read NVMe JSON configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_read_config (nvme_root_t r , const char *config_file );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd>nvme_root_t object</dd> 
<dt>config_file</dt> 
<dd>JSON configuration file</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Read in the contents of <i>config_file</i> and merge them with the elements in <i>r</i>.</p> <h2>RETURN</h2>
<p>0 on success, -1 on failure with errno set.</p>
