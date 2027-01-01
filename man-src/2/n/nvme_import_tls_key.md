---
title: "nvme_import_tls_key(2)"
name: "nvme_import_tls_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_import_tls_key/"
description: "nvme_import_tls_key – Import a TLS key"
---

<p>nvme_import_tls_key – Import a TLS key</p> <h2>SYNOPSIS</h2>
<pre><code>unsigned char * nvme_import_tls_key (const char *encoded_key , int *key_len , unsigned int *hmac );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>encoded_key</dt> 
<dd>TLS key in PSK interchange format</dd> 
<dt>key_len</dt> 
<dd>Length of the resulting key data</dd> 
<dt>hmac</dt> 
<dd>HMAC algorithm</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Imports <i>key_data</i> in the PSK Interchange format as defined in section 3.6.1.5 of the NVMe TCP Transport specification.</p> <h2>RETURN</h2>
<p>The raw data of the PSK or NULL with errno set on error. It is the responsibility of the caller to free the returned string.</p>
