---
title: "nng_tls_config_auth_mode(3)"
name: "nng_tls_config_auth_mode"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_config_auth_mode/"
description: "nng_tls_config_auth_mode – configure authentication mode"
---

<p>nng_tls_config_auth_mode – configure authentication mode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/supplemental/tls/tls.h&gt;
typedef enum nng_tls_auth_mode {
        NNG_TLS_AUTH_MODE_NONE,
        NNG_TLS_AUTH_MODE_OPTIONAL,
        NNG_TLS_AUTH_MODE_REQUIRED
} nng_tls_auth_mode;
int nng_tls_config_auth_mode(nng_tls_config *cfg, nng_tls_auth_mode mode);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_config_auth_mode() function configures the authentication mode to be used for TLS sessions using this configuration object.</p>
<p>The possible modes are:</p>
<p>NNG_TLS_AUTH_MODE_NONE</p>
<p>No authentication of the TLS peer is performed. This is the default for TLS servers, which most typically do not authenticate their clients.</p>
<p>NNG_TLS_AUTH_MODE_OPTIONAL</p>
<p>If a certificate is presented by the peer, then it is validated. However, if the peer does not present a valid certificate, then the session is allowed to proceed without authentication.</p>
<p>NNG_TLS_AUTH_MODE_REQUIRED</p>
<p>A check is made to ensure that the peer has presented a valid certificate used for the session. If the peer’s certificate is invalid or missing, then the session is refused. This is the default for clients.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EINVAL</p>
<p>An invalid <i>mode</i> was specified.</p>
<p>NNG_EBUSY</p>
<p>The configuration <i>cfg</i> is already in use, and cannot be modified.</p> <h2>SEE ALSO</h2>
<p>nng_strerror(3), nng_tls_config_alloc(3tls), nng_tls_config_ca_chain(3tls), nng_tls_config_ca_file(3tls), nng_tls_config_server_name(3tls), nng(7)</p>
