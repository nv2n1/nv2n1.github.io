---
title: "nvme_host_is_pdc_enabled(2)"
name: "nvme_host_is_pdc_enabled"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_host_is_pdc_enabled/"
description: "nvme_host_is_pdc_enabled – Is Persistenct Discovery Controller enabled"
---

<p>nvme_host_is_pdc_enabled – Is Persistenct Discovery Controller enabled</p> <h2>SYNOPSIS</h2>
<pre><code>bool nvme_host_is_pdc_enabled (nvme_host_t h , bool fallback );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd>Host which to check if PDC is enabled</dd> 
<dt>fallback</dt> 
<dd>The fallback default value of the flag when <i>nvme_host_set_pdc_enabled</i> has not be used to set the flag.</dd>
</dl> <h2>RETURN</h2>
<p>true if PDC is enabled for <i>h</i>, else false</p>
