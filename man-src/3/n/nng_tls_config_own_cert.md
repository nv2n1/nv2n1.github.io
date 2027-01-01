---
title: "nng_tls_config_own_cert(3)"
name: "nng_tls_config_own_cert"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_config_own_cert/"
description: "nng_tls_config_own_cert – configure own certificate and key"
---

<p>nng_tls_config_own_cert – configure own certificate and key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/supplemental/tls/tls.h&gt;
int nng_tls_config_own_cert(nng_tls_config *cfg, const char *cert,
    const char *key, const char *pass);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_config_own_cert() function configures a certificate <i>cert</i> identifying the local side of a TLS connection used with <i>cfg</i>, along with an associated private or secret key <i>key</i>. The certificate may be a chain, with the leaf signer first and the root at the end. The self-signed certificate at the end can be omitted. (The client should already have it, and will have to in order to validate this certificate anyway).</p>
<p>The <i>key</i> may be encrypted with a password, in which can be supplied in <i>pass</i>. The value NULL should be supplied for <i>pass</i> if the key is not encrypted.</p>
<p>On servers, it is possible to call this function multiple times for the same configuration. This can be useful for specifying different parameters to be used for different cryptographic algorithms.</p>
<p>The certificate located in <i>cert</i> and <i>key</i> must be NUL (\0) terminated C strings containing <i>PEM</i> &lt;https://tools.ietf.org/html/rfc7468&gt; formatted material.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EBUSY</p>
<p>The configuration <i>cfg</i> is already in use, and cannot be modified.</p>
<p>NNG_EINVAL</p>
<p>An invalid <i>cert</i> or <i>key</i> was supplied.</p> <h2>SEE ALSO</h2>
<p>nng_strerror(3), nng_tls_config_alloc(3tls), nng_tls_config_cert_key_file(3tls), nng(7)</p>
