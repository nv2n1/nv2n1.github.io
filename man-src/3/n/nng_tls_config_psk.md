---
title: "nng_tls_config_psk(3)"
name: "nng_tls_config_psk"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_config_psk/"
description: "nng_tls_config_psk – configure pre-shared keys (PSK) for TLS"
---

<p>nng_tls_config_psk – configure pre-shared keys (PSK) for TLS</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/supplemental/tls/tls.h&gt;
int nng_tls_config_psk(nng_tls_config *cfg, const char *identity,
    const uint8_t *key, size_t key_len);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_config_psk() function configures a pre-shared secret to use for TLS connections.</p>
<p>Client mode configurations can call this just once, to set their own <i>identity</i> and a single <i>key</i> of <i>key_len</i> bytes in size.</p>
<p>Server mode configurations can call this multiple times, and servers will look up the appropriate key to use when a client connects.</p>
<p>The <i>identity</i> may be thought of at some level as a public value like a user name, and the <i>key</i> of course is the confidential material used to establish keys. Both parties my have the same values for <i>identity</i>, <i>key</i>, and <i>key_len</i>.</p>
<p>Implementations may impose limits on whether this functionality is supported, as well as limitations on the length of keys or identities, but generally key lengths of up to 32 bytes as well as identities of up to 64 bytes will be supported wherever PSK configurations are present.</p>
<p>Note that while some implementations may allow arbitrary byte patterns in the identity, this implementation does not support embedded zero bytes, and assumes that the values are printable (for logging).</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_EBUSY</p>
<p>The configuration <i>cfg</i> is already in use, and cannot be modified.</p>
<p>NNG_EINVAL</p>
<p>Invalid parameters were supplied.</p> <h2>SEE ALSO</h2>
<p>nng_strerror(3), nng_tls_config_alloc(3tls), nng(7)</p>
