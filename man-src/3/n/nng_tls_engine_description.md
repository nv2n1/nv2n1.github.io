---
title: "nng_tls_engine_description(3)"
name: "nng_tls_engine_description"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_tls_engine_description/"
description: "nng_tls_engine_description – TLS engine description"
---

<p>nng_tls_engine_description – TLS engine description</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/supplemental/tls/tls.h&gt;
const char *nng_tls_engine_description(void);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_tls_engine_description() returns a short description for the current TLS engine. If no engine is registered, then the empty string (&quot;&quot;) is returned. This is principally useful for diagnostic purposes.</p> <h2>RETURN VALUES</h2>
<p>The description of the engine of the engine.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_tls_engine_name(3tls), nng_tls_engine(5), nng(7)</p>
