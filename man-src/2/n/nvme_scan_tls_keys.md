---
title: "nvme_scan_tls_keys(2)"
name: "nvme_scan_tls_keys"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_scan_tls_keys/"
description: "nvme_scan_tls_keys – Iterate over TLS keys in a keyring"
---

<p>nvme_scan_tls_keys – Iterate over TLS keys in a keyring</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_scan_tls_keys (const char *keyring , nvme_scan_tls_keys_cb_t cb , void *data );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>keyring</dt> 
<dd>Keyring holding TLS keys</dd> 
<dt>cb</dt> 
<dd>Callback function</dd> 
<dt>data</dt> 
<dd>Pointer for data to be passed to <i>cb</i></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Iterates <i>keyring</i> and call <i>cb</i> for each TLS key. When <i>keyring</i> is NULL the default '.nvme' keyring is used. A TLS key must be of type 'psk' and the description must be of the form 'NVMe&lt;0|1&gt;&lt;R|G&gt;0&lt;1|2&gt; &lt;identity&gt;', otherwise it will be skipped during iteration.</p> <h2>RETURN</h2>
<p>Number of keys for which <i>cb</i> was called, or -1 with errno set on error.</p>
