---
title: "nvme_revoke_tls_key(2)"
name: "nvme_revoke_tls_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_revoke_tls_key/"
description: "nvme_revoke_tls_key – Revoke TLS key from keyring"
---

<p>nvme_revoke_tls_key – Revoke TLS key from keyring</p> <h2>SYNOPSIS</h2>
<pre><code>long nvme_revoke_tls_key (const char *keyring , const char *key_type , const char *identity );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>keyring</dt> 
<dd>Keyring to use</dd> 
<dt>key_type</dt> 
<dd>Type of the key to revoke</dd> 
<dt>identity</dt> 
<dd>Key identity string</dd>
</dl> <h2>RETURN</h2>
<p>0 on success or on failure -1 with errno set.</p>
