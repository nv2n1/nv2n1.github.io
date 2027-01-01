---
title: "nng_tls_config_cert_key_file(3)"
name: "nng_tls_config_cert_key_file"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_config_cert_key_file/"
description: "nng_tls_config_cert_key_file – load own certificate and key from file"
---

<p>nng_tls_config_cert_key_file – load own certificate and key from file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/supplemental/tls/tls.h&gt;
int nng_tls_config_cert_key_file(nng_tls_config *cfg, const char *path,
    const char *pass);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_config_cert_key_file() function loads a certificate (or certificate chain) and a private key from the file named by <i>path</i>.</p>
<p>The file must contain both the <i>PEM</i> &lt;https://tools.ietf.org/html/rfc7468&gt; encoded certificate and associated private key, which will be used when establishing TLS sessions using <i>cfg</i>. It may contain additional certificates leading to a validation chain, with the leaf certificate first. There is no need to include the self-signed root, as the peer will need to have that already in order to perform its own validation.</p>
<p>The private key may be encrypted with a password, in which can be supplied in <i>pass</i>. The value NULL should be supplied for <i>pass</i> if the key is not encrypted.</p>
<p>On servers, it is possible to call this function multiple times for the same configuration. This can be useful for specifying different parameters to be used for different cryptographic algorithms.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EBUSY</p>
<p>The configuration <i>cfg</i> is already in use, and cannot be modified.</p>
<p>NNG_EINVAL</p>
<p>The contents of <i>path</i> are invalid.</p>
<p>NNG_ENOENT</p>
<p>The file named by <i>path</i> does not exist.</p>
<p>NNG_EPERM</p>
<p>The file named by <i>path</i> cannot be opened.</p> <h2>SEE ALSO</h2>
<p>nng_strerror(3), nng_tls_config_alloc(3tls), nng_tls_config_own_cert(3tls), nng(7)</p>
