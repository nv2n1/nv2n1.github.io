---
title: "nvmf_connect_disc_entry(2)"
name: "nvmf_connect_disc_entry"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_connect_disc_entry/"
description: "nvmf_connect_disc_entry – Connect controller based on the discovery log page entry"
---

<p>nvmf_connect_disc_entry – Connect controller based on the discovery log page entry</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ctrl_t nvmf_connect_disc_entry (nvme_host_t h , struct nvmf_disc_log_entry *e , const struct nvme_fabrics_config *defcfg , bool *discover );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd>Host to which the controller should be connected</dd> 
<dt>e</dt> 
<dd>Discovery log page entry</dd> 
<dt>defcfg</dt> 
<dd>Default configuration to be used for the new controller</dd> 
<dt>discover</dt> 
<dd>Set to 'true' if the new controller is a discovery controller</dd>
</dl> <h2>RETURN</h2>
<p>Pointer to the new controller</p>
