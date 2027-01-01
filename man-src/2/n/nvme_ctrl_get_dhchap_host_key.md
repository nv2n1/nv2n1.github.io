---
title: "nvme_ctrl_get_dhchap_host_key(2)"
name: "nvme_ctrl_get_dhchap_host_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_dhchap_host_key/"
description: "nvme_ctrl_get_dhchap_host_key – Return host key"
---

<p>nvme_ctrl_get_dhchap_host_key – Return host key</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ctrl_get_dhchap_host_key (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller to be checked</dd>
</dl> <h2>RETURN</h2>
<p>DH-HMAC-CHAP host key or NULL if not set</p>
