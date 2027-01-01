---
title: "nng_tls_config_ca_file(3)"
name: "nng_tls_config_ca_file"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_config_ca_file/"
description: "nng_tls_config_ca_file – load certificate authority from file"
---

<p>nng_tls_config_ca_file – load certificate authority from file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/supplemental/tls/tls.h&gt;
int nng_tls_config_ca_file(nng_tls_config *cfg, const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_config_ca_file() function configures the certificate authority certificate chain and optional revocation list by loading the certificates (and revocation list if present) from a single named file. The file must at least one X.509 certificate in <i>PEM</i> &lt;https://tools.ietf.org/html/rfc7468&gt; format, and may contain multiple such certificates, as well as zero or more PEM CRL objects. This information is used to validate certificates that are presented by peers, when using the configuration <i>cfg</i>.</p>

<p><br/>
<b>Note</b></p><p>Certificates <b>must</b> be configured when using the authentication mode <br/> NNG_TLS_AUTH_MODE_REQUIRED.</p>
 
<p><br/>
<b>Tip</b></p><p>This function may be called multiple times, to add additional chains <br/> to a configuration, without affecting those added previously.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EBUSY</p>
<p>The configuration <i>cfg</i> is already in use, and cannot be modified.</p>
<p>NNG_EINVAL</p>
<p>The contents of <i>path</i> are invalid or do not contain a valid PEM certificate.</p>
<p>NNG_ENOENT</p>
<p>The file <i>path</i> does not exist.</p>
<p>NNG_EPERM</p>
<p>The file <i>path</i> is not readable.</p> <h2>SEE ALSO</h2>
<p>nng_strerror(3), nng_tls_config_alloc(3tls), nng_tls_config_auth_mode(3tls), nng_tls_config_ca_chain(3tls), nng(7)</p>
