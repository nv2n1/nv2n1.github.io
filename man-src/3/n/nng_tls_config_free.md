---
title: "nng_tls_config_free(3)"
name: "nng_tls_config_free"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_config_free/"
description: "nng_tls_config_free – deallocate a TLS configuration object"
---

<p>nng_tls_config_free – deallocate a TLS configuration object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/supplemental/tls/tls.h&gt;
void nng_tls_config_free(nng_tls_config *cfg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_config_free() decrements the reference count on the TLS configuration object pointed to by <i>cfg</i>, and if the resulting reference count is zero, then deallocates the configuration object.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_tls_config_alloc(3tls), nng(7)</p>
