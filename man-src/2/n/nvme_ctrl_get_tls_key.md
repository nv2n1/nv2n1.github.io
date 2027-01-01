---
title: "nvme_ctrl_get_tls_key(2)"
name: "nvme_ctrl_get_tls_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_tls_key/"
description: "nvme_ctrl_get_tls_key – Return Derive TLS PSK"
---

<p>nvme_ctrl_get_tls_key – Return Derive TLS PSK</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ctrl_get_tls_key (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller to be used for the lookup</dd>
</dl> <h2>RETURN</h2>
<p>Key in PSK interchange format or NULL if not set</p>
