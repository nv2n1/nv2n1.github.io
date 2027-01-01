---
title: "nng_tls_config_alloc(3)"
name: "nng_tls_config_alloc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_config_alloc/"
description: "nng_tls_config_alloc – allocate TLS configuration object"
---

<p>nng_tls_config_alloc – allocate TLS configuration object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/supplemental/tls/tls.h&gt;
typedef enum nng_tls_mode {
    NNG_TLS_MODE_CLIENT,
    NNG_TLS_MODE_SERVER
} nng_tls_mode;
int nng_tls_config_alloc(nng_tls_config **cfgp, nng_tls_mode mode);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_config_alloc() function creates a newly initialized <i>Transport Layer Security</i> &lt;https://tools.ietf.org/html/rfc5246&gt;) configuration object, and stores a pointer to it in the value pointed to by <i>cfgp</i>.</p>
<p>This object is initialized for use when acting as either a client (NNG_TLS_MODE_CLIENT) or as a server (NNG_TLS_MODE_SERVER), depending on the value of <i>mode</i>.</p>
<p>A TLS object can be further modified by functions that set the security keys used, peer certificates, protocol policies, and so forth.</p>
<p>A single TLS configuration object can be used with multiple TLS streams or services. The underlying system uses reference counting to ensure that object is not inadvertently freed while in use.</p>
<p>A configuration object created with nng_tls_config_alloc() starts with a reference count of one. The reference count may be incremented using nng_tls_config_hold() and may be decremented with nng_tls_config_free().</p>
<p>Also note that a TLS configuration object becomes read-only after it is first used with a service. After this points, attempts to apply further changes to the configuration will result in NNG_EBUSY.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EINVAL</p>
<p>An invalid <i>mode</i> was specified.</p> <h2>SEE ALSO</h2>
<p>nng_strerror(3), nng_tls_config_auth_mode(3tls), nng_tls_config_ca_chain(3tls), nng_tls_config_own_cert(3tls), nng_tls_config_free(3tls), nng_tls_config_hold(3tls), nng_tls_config_server_name(3tls), nng_tls_config(5), nng(7)</p>
