---
title: "nvme_insert_tls_key_compat(2)"
name: "nvme_insert_tls_key_compat"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_insert_tls_key_compat/"
description: "nvme_insert_tls_key_compat – Derive and insert TLS key"
---

<p>nvme_insert_tls_key_compat – Derive and insert TLS key</p> <h2>SYNOPSIS</h2>
<pre><code>long nvme_insert_tls_key_compat (const char *keyring , const char *key_type , const char *hostnqn , const char *subsysnqn , int version , int hmac , unsigned char *configured_key , int key_len );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>keyring</dt> 
<dd>Keyring to use</dd> 
<dt>key_type</dt> 
<dd>Type of the resulting key</dd> 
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
<p>Derives a 'retained' TLS key as specified in NVMe TCP 1.0a (if <i>version</i> s set to '0') or NVMe TP8028 (if <i>version</i> is set to '1) and stores it as type <i>key_type</i> in the keyring specified by <i>keyring</i>. This version differs from <i></i><b>nvme_insert_tls_key_versioned</b> in that it uses the original implementation for HKDF Expand-Label which does not prefix the 'info' and 'label' strings with the length.</p> <h2>RETURN</h2>
<p>The key serial number if the key could be inserted into the keyring or 0 with errno otherwise.</p>
