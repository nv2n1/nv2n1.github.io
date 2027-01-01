---
title: "nng_tls_config_hold(3)"
name: "nng_tls_config_hold"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_config_hold/"
description: "nng_tls_config_hold – hold TLS configuration object"
---

<p>nng_tls_config_hold – hold TLS configuration object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
#include &lt;nng/supplemental/tls/tls.h&gt;
void nng_tls_config_alloc(nng_tls_config *cfg);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_config_hold() increments the reference count on the configuration object named by <i>cfg</i>, thereby preventing it from being freed while in use.</p>
<p>The hold can be released by calling nng_tls_config_free().</p>
<p>Multiple holds can be placed on a configuration object; the object will not be freed until the last hold is released.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_tls_config_alloc(3tls), nng_tls_config_free(3tls), nng(7)</p>
