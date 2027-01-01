---
title: "nvme_export_tls_key_versioned(2)"
name: "nvme_export_tls_key_versioned"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_export_tls_key_versioned/"
description: "nvme_export_tls_key_versioned – Export a TLS pre-shared key"
---

<p>nvme_export_tls_key_versioned – Export a TLS pre-shared key</p> <h2>SYNOPSIS</h2>
<pre><code>char * nvme_export_tls_key_versioned (unsigned char version , unsigned char hmac , const unsigned char *key_data , size_t key_len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>version</dt> 
<dd>Indicated the representation of the TLS PSK</dd> 
<dt>hmac</dt> 
<dd>HMAC algorithm used to transfor the configured PSK in a retained PSK</dd> 
<dt>key_data</dt> 
<dd>Raw data of the key</dd> 
<dt>key_len</dt> 
<dd>Length of <i>key_data</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns <i>key_data</i> in the PSK Interchange format as defined in section 3.6.1.5 of the NVMe TCP Transport specification.</p> <h2>RETURN</h2>
<p>The string containing the TLS identity or NULL with errno set on error. It is the responsibility of the caller to free the returned string.</p>
