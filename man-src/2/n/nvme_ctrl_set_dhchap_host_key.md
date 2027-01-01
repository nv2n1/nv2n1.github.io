---
title: "nvme_ctrl_set_dhchap_host_key(2)"
name: "nvme_ctrl_set_dhchap_host_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_set_dhchap_host_key/"
description: "nvme_ctrl_set_dhchap_host_key – Set host key"
---

<p>nvme_ctrl_set_dhchap_host_key – Set host key</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_ctrl_set_dhchap_host_key (nvme_ctrl_t c , const char *key );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Host for which the key should be set</dd> 
<dt>key</dt> 
<dd>DH-HMAC-CHAP Key to set or NULL to clear existing key</dd>
</dl>
