---
title: "nvme_export_tls_key(2)"
name: "nvme_export_tls_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_export_tls_key/"
description: "nvme_export_tls_key – Export a TLS key"
---

<p>nvme_export_tls_key – Export a TLS key</p> <h2>SYNOPSIS</h2>
<pre><code>char * nvme_export_tls_key (const unsigned char *key_data , int key_len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>key_data</dt> 
<dd>Raw data of the key</dd> 
<dt>key_len</dt> 
<dd>Length of <i>key_data</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns <i>key_data</i> in the PSK Interchange format as defined in section 3.6.1.5 of the NVMe TCP Transport specification.</p> <h2>RETURN</h2>
<p>The string containing the TLS identity or NULL with errno set on error. It is the responsibility of the caller to free the returned string.</p>
