---
title: "nvme_mi_aem_get_fd(2)"
name: "nvme_mi_aem_get_fd"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_get_fd/"
description: "nvme_mi_aem_get_fd – Returns the pollable fd for AEM data available"
---

<p>nvme_mi_aem_get_fd – Returns the pollable fd for AEM data available</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_aem_get_fd (nvme_mi_ep_t ep );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>The endpoint being monitored for asynchronous data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This populated structure can be polled from the application to understand if a call to <b>nvme_mi_aem_process</b> is required (when a poll returns &gt; 0).</p> <h2>RETURN</h2>
<p>The fd value or -1 if error</p>
