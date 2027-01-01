---
title: "nvme_ctrl_get_dhchap_key(2)"
name: "nvme_ctrl_get_dhchap_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_dhchap_key/"
description: "nvme_ctrl_get_dhchap_key – Return controller key"
---

<p>nvme_ctrl_get_dhchap_key – Return controller key</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ctrl_get_dhchap_key (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller for which the key should be set</dd>
</dl> <h2>RETURN</h2>
<p>DH-HMAC-CHAP controller key or NULL if not set</p>
