---
title: "nvme_ctrl_set_tls_key(2)"
name: "nvme_ctrl_set_tls_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_set_tls_key/"
description: "nvme_ctrl_set_tls_key – Set Derive TLS PSK"
---

<p>nvme_ctrl_set_tls_key – Set Derive TLS PSK</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_ctrl_set_tls_key (nvme_ctrl_t c , const char *key );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller for which the key should be set</dd> 
<dt>key</dt> 
<dd>Key in interchange format or NULL to clear existing key</dd>
</dl>
