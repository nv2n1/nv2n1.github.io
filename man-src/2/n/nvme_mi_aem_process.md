---
title: "nvme_mi_aem_process(2)"
name: "nvme_mi_aem_process"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_process/"
description: "nvme_mi_aem_process – Process AEM on the provided endpoint"
---

<p>nvme_mi_aem_process – Process AEM on the provided endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_aem_process (nvme_mi_ep_t ep , void *userdata );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>Endpoint to process</dd> 
<dt>userdata</dt> 
<dd>Application provided context pointer for callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Call this if <b>poll</b> indicates data is available on the fd provided by <b>nvme_mi_aem_get_fd</b></p>
<p>This will call the fn pointer, aem_handler, provided with nvme_mi_aem_config and the application can call <b>nvme_mi_aem_get_next_event</b> from within this callback to get aem event data. The callback function should return NVME_MI_AEM_HNA_ACK for normal operation.</p> <h2>RETURN</h2>
<p>0 is a success, nonzero is an error and errno may be read for further details</p>
