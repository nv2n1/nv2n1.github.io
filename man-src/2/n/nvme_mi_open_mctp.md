---
title: "nvme_mi_open_mctp(2)"
name: "nvme_mi_open_mctp"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_open_mctp/"
description: "nvme_mi_open_mctp – Create an endpoint using a MCTP connection."
---

<p>nvme_mi_open_mctp – Create an endpoint using a MCTP connection.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_mi_ep_t nvme_mi_open_mctp (nvme_root_t root , unsigned int netid , uint8_t eid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>root</dt> 
<dd>root object to create under</dd> 
<dt>netid</dt> 
<dd>MCTP network ID on this system</dd> 
<dt>eid</dt> 
<dd>MCTP endpoint ID</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Transport-specific endpoint initialization for MI-connected endpoints. Once an endpoint is created, the rest of the API is transport-independent.</p>
<p>See <i>nvme_mi_close</i></p> <h2>RETURN</h2>
<p>New endpoint object for <i>netid</i> &amp; <i>eid</i>, or NULL on failure.</p>
