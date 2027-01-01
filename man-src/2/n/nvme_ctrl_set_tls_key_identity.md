---
title: "nvme_ctrl_set_tls_key_identity(2)"
name: "nvme_ctrl_set_tls_key_identity"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_set_tls_key_identity/"
description: "nvme_ctrl_set_tls_key_identity – Set Derive TLS Identity"
---

<p>nvme_ctrl_set_tls_key_identity – Set Derive TLS Identity</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_ctrl_set_tls_key_identity (nvme_ctrl_t c , const char *identity );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller for which the key should be set</dd> 
<dt>identity</dt> 
<dd>Derive TLS identity or NULL to clear existing key</dd>
</dl>
