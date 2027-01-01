---
title: "nvme_host_set_pdc_enabled(2)"
name: "nvme_host_set_pdc_enabled"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_host_set_pdc_enabled/"
description: "nvme_host_set_pdc_enabled – Set Persistent Discovery Controller flag"
---

<p>nvme_host_set_pdc_enabled – Set Persistent Discovery Controller flag</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_host_set_pdc_enabled (nvme_host_t h , bool enabled );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd>Host for which the falg should be set</dd> 
<dt>enabled</dt> 
<dd>The bool to set the enabled flag</dd>
</dl> <h2>DESCRIPTION</h2>
<p>When <b>nvme_host_set_pdc_enabled</b> is not used to set the PDC flag, <b>nvme_host_is_pdc_enabled</b> will return the default value which was passed into the function and not the undefined flag value.</p>
