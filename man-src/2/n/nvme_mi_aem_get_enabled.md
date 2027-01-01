---
title: "nvme_mi_aem_get_enabled(2)"
name: "nvme_mi_aem_get_enabled"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_get_enabled/"
description: "nvme_mi_aem_get_enabled – Return information on which AEs are enabled"
---

<p>nvme_mi_aem_get_enabled – Return information on which AEs are enabled</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_aem_get_enabled (nvme_mi_ep_t ep , struct nvme_mi_aem_enabled_map *enabled );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>Endpoint to check enabled status</dd> 
<dt>enabled</dt> 
<dd>nvme_mi_aem_enabled_map indexed by AE event ID of enabled state</dd>
</dl> <h2>RETURN</h2>
<p>0 is a success, nonzero is an error and errno may be read for further details</p>
