---
title: "nvme_mi_aem_disable(2)"
name: "nvme_mi_aem_disable"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_disable/"
description: "nvme_mi_aem_disable – Disable AE on the provided endpoint"
---

<p>nvme_mi_aem_disable – Disable AE on the provided endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_aem_disable (nvme_mi_ep_t ep );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>Endpoint to disable AEs</dd>
</dl> <h2>RETURN</h2>
<p>0 is a success, nonzero is an error and errno may be read for further details</p>
