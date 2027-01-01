---
title: "nvme_host_set_dhchap_key(2)"
name: "nvme_host_set_dhchap_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_host_set_dhchap_key/"
description: "nvme_host_set_dhchap_key – set host key"
---

<p>nvme_host_set_dhchap_key – set host key</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_host_set_dhchap_key (nvme_host_t h , const char *key );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd>Host for which the key should be set</dd> 
<dt>key</dt> 
<dd>DH-HMAC-CHAP Key to set or NULL to clear existing key</dd>
</dl>
