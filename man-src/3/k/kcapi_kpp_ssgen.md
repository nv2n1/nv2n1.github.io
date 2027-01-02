---
title: "kcapi_kpp_ssgen(3)"
name: "kcapi_kpp_ssgen"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_kpp_ssgen/"
description: "kcapi_kpp_ssgen – generate a shared secret"
---

<p>kcapi_kpp_ssgen – generate a shared secret</p> <h2>SYNOPSIS</h2>
<pre><code>ssize_t kcapi_kpp_ssgen(struct kcapi_handle * handle, const uint8_t * pubkey, size_t pubkeylen, uint8_t * ss, size_t sslen, int access);</code></pre><h2>ARGUMENTS</h2>
<p><i>handle</i></p>
<p>[in] cipher handle</p>
<p><i>pubkey</i></p>
<p>[in] public key of peer that shall be used to generate the shared secret with</p>
<p><i>pubkeylen</i></p>
<p>[in] length of the public key buffer</p>
<p><i>ss</i></p>
<p>[out] generated shared secret</p>
<p><i>sslen</i></p>
<p>[in] length of key buffer</p>
<p><i>access</i></p>
<p>[in] kernel access type (KCAPI_ACCESS_HEURISTIC - use internal heuristic for fastest kernel access; KCAPI_ACCESS_VMSPLICE - use vmsplice access; KCAPI_ACCESS_SENDMSG - sendmsg access)</p> <h2>DESCRIPTION</h2>
<p><i>return</i> number of bytes returned by the shared secret generation operation upon success; a negative errno-style error code if an error occurred</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
