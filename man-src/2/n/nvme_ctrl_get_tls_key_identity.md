---
title: "nvme_ctrl_get_tls_key_identity(2)"
name: "nvme_ctrl_get_tls_key_identity"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_tls_key_identity/"
description: "nvme_ctrl_get_tls_key_identity – Return Derive TLS Identity"
---

<p>nvme_ctrl_get_tls_key_identity – Return Derive TLS Identity</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ctrl_get_tls_key_identity (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller to be used for the lookup</dd>
</dl> <h2>RETURN</h2>
<p>Derive TLS Identity or NULL if not set</p>
