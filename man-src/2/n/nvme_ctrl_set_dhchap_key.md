---
title: "nvme_ctrl_set_dhchap_key(2)"
name: "nvme_ctrl_set_dhchap_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_set_dhchap_key/"
description: "nvme_ctrl_set_dhchap_key – Set controller key"
---

<p>nvme_ctrl_set_dhchap_key – Set controller key</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_ctrl_set_dhchap_key (nvme_ctrl_t c , const char *key );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller for which the key should be set</dd> 
<dt>key</dt> 
<dd>DH-HMAC-CHAP Key to set or NULL to clear existing key</dd>
</dl>
