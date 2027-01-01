---
title: "nvme_host_get_dhchap_key(2)"
name: "nvme_host_get_dhchap_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_host_get_dhchap_key/"
description: "nvme_host_get_dhchap_key – Return host key"
---

<p>nvme_host_get_dhchap_key – Return host key</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_host_get_dhchap_key (nvme_host_t h );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd>Host for which the key should be returned</dd>
</dl> <h2>RETURN</h2>
<p>DH-HMAC-CHAP host key or NULL if not set</p>
