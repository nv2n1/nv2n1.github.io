---
title: "nvme_mi_aem_enable(2)"
name: "nvme_mi_aem_enable"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_enable/"
description: "nvme_mi_aem_enable – Enable AE on the provided endpoint"
---

<p>nvme_mi_aem_enable – Enable AE on the provided endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_aem_enable (nvme_mi_ep_t ep , struct nvme_mi_aem_config *config , void *userdata );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>Endpoint to enable AEs</dd> 
<dt>config</dt> 
<dd>AE configuraiton including which events are enabled and the callback function</dd> 
<dt>userdata</dt> 
<dd>Application provided context pointer for callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is called to enable AE on the endpoint. Endpoint will provide initial state (if any) of enabled AEs and application can parse those via the aem_handler fn pointer in callbacks. Thes can be obtained in the callback by calling <b>nvme_mi_aem_get_next_event</b>.</p>
<p>Application should poll the fd that can be obtained from nvme_mi_aem_get_fd and then call <b>nvme_mi_aem_process</b> when <b>poll</b> indicates data available.</p>
<p>A call to <b>nvme_mi_aem_process</b> will grab AEM data and call the aem_handler fn pointer. At this point the application can call <b>nvme_mi_aem_get_next_event</b> to get information for each triggered event.</p> <h2>RETURN</h2>
<p>0 is a success, nonzero is an error and errno may be read for further details</p>
