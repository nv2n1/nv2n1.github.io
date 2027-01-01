---
title: "nvme_gen_dhchap_key(2)"
name: "nvme_gen_dhchap_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_gen_dhchap_key/"
description: "nvme_gen_dhchap_key – DH-HMAC-CHAP key generation"
---

<p>nvme_gen_dhchap_key – DH-HMAC-CHAP key generation</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_gen_dhchap_key (char *hostnqn , enum nvme_hmac_alg hmac , unsigned int key_len , unsigned char *secret , unsigned char *key );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>hostnqn</dt> 
<dd>Host NVMe Qualified Name</dd> 
<dt>hmac</dt> 
<dd>HMAC algorithm</dd> 
<dt>key_len</dt> 
<dd>Output key length</dd> 
<dt>secret</dt> 
<dd>Secret to used for digest</dd> 
<dt>key</dt> 
<dd>Generated DH-HMAC-CHAP key</dd>
</dl> <h2>RETURN</h2>
<p>If key generation was successful the function returns 0 or -1 with errno set otherwise.</p>
