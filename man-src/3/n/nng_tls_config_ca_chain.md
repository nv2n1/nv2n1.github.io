---
title: "nng_tls_config_ca_chain(3)"
name: "nng_tls_config_ca_chain"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_config_ca_chain/"
description: "nng_tls_config_ca_chain – configure certificate authority certificate chain"
---

<p>nng_tls_config_ca_chain – configure certificate authority certificate chain</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/supplemental/tls/tls.h&gt;
int nng_tls_config_ca_chain(nng_tls_config *cfg, const char *chain, const char *crl);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_config_ca_chain() function configures a certificate or certificate chain to be used when validating peers using the configuration <i>cfg</i>.</p>

<p><br/>
<b>Note</b></p><p>Certificates <b>must</b> be configured when using the authentication mode <br/> NNG_TLS_AUTH_MODE_REQUIRED.</p>
 
<p><br/>
<b>Tip</b></p><p>This function may be called multiple times, to add additional chains <br/> to a configuration, without affecting those added previously.</p>
 <p>The certificates located in <i>chain</i> must be a zero-terminated C string in <i>PEM</i> &lt;https://tools.ietf.org/html/rfc7468&gt; format. Multiple certificates may appear concatenated together, with the leaf certificate listed first.</p>
<p>The <i>crl</i> may be NULL, or may also be a C string containing a PEM format certificate revocation list for the associated authority.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EBUSY</p>
<p>The configuration <i>cfg</i> is already in use, and cannot be modified.</p>
<p>NNG_EINVAL</p>
<p>An invalid <i>chain</i> or <i>crl</i> was supplied.</p> <h2>SEE ALSO</h2>
<p>nng_strerror(3), nng_tls_config_alloc(.3tls), nng_tls_config_auth_mode(.3tls), nng_tls_config_ca_file(.3tls), nng(7)</p>
