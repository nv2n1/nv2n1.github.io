---
title: "nvmf_update_config(2)"
name: "nvmf_update_config"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_update_config/"
description: "nvmf_update_config – Update fabrics configuration values"
---

<p>nvmf_update_config – Update fabrics configuration values</p> <h2>SYNOPSIS</h2>
<pre><code>void nvmf_update_config (nvme_ctrl_t c , const struct nvme_fabrics_config *cfg );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller to be modified</dd> 
<dt>cfg</dt> 
<dd>Updated configuration values</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Updates the values from <i>c</i> with the configuration values from <i>cfg</i>; all non-default values from <i>cfg</i> will overwrite the values in <i>c</i>.</p>
