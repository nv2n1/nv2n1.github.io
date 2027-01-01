---
title: "nng_tls_engine_name(3)"
name: "nng_tls_engine_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_engine_name/"
description: "nng_tls_engine_name – TLS engine name"
---

<p>nng_tls_engine_name – TLS engine name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/supplemental/tls/tls.h&gt;
const char *nng_tls_engine_name(void);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_engine_name() returns a short name for the current TLS engine. If no engine is registered, then the special name &quot;none&quot; is returned.</p> <h2>RETURN VALUES</h2>
<p>The name of the engine.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_tls_engine_description(3tls), nng_tls_engine(5) nng(7)</p>
