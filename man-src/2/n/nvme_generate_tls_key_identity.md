---
title: "nvme_generate_tls_key_identity(2)"
name: "nvme_generate_tls_key_identity"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_generate_tls_key_identity/"
description: "nvme_generate_tls_key_identity – Generate the TLS key identity"
---

<p>nvme_generate_tls_key_identity – Generate the TLS key identity</p> <h2>SYNOPSIS</h2>
<pre><code>char * nvme_generate_tls_key_identity (const char *hostnqn , const char *subsysnqn , int version , int hmac , unsigned char *configured_key , int key_len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>hostnqn</dt> 
<dd>Host NVMe Qualified Name</dd> 
<dt>subsysnqn</dt> 
<dd>Subsystem NVMe Qualified Name</dd> 
<dt>version</dt> 
<dd>Key version to use</dd> 
<dt>hmac</dt> 
<dd>HMAC algorithm</dd> 
<dt>configured_key</dt> 
<dd>Configured key data to derive the key from</dd> 
<dt>key_len</dt> 
<dd>Length of <i>configured_key</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Derives a 'retained' TLS key as specified in NVMe TCP and generate the corresponding TLs identity.</p> <h2>RETURN</h2>
<p>The string containing the TLS identity. It is the responsibility of the caller to free the returned string. On error NULL is returned with errno set.</p>
