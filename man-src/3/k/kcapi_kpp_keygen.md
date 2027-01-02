---
title: "kcapi_kpp_keygen(3)"
name: "kcapi_kpp_keygen"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_kpp_keygen/"
description: "kcapi_kpp_keygen – generate a public key"
---

<p>kcapi_kpp_keygen – generate a public key</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_kpp_keygen(struct kcapi_handle * handle, uint8_t * pubkey, size_t pubkeylen, int access);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>pubkey</i></p>
<p>[out] generated public key</p>
<p><i>pubkeylen</i></p>
<p>[in] length of key buffer</p>
<p><i>access</i></p>
<p>[in] kernel access type (KCAPI_ACCESS_HEURISTIC - use internal heuristic for fastest kernel access; KCAPI_ACCESS_VMSPLICE - use vmsplice access; KCAPI_ACCESS_SENDMSG - sendmsg access)</p> <h2>DESCRIPTION</h2>
<p><i>return</i> number of bytes returned by the key generation operation upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
