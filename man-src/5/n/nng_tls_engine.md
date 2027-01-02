---
title: "nng_tls_engine(5)"
name: "nng_tls_engine"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_tls_engine/"
description: "nng_tls_engine – TLS engine implementation"
---

<p>nng_tls_engine – TLS engine implementation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/supplemental/tls/tls.h&gt;
#include &lt;nng/supplemental/tls/engine.h&gt;
typedef struct nng_tls_engine_s nng_tls_engine;</code></pre><h2>DESCRIPTION</h2>
<p>The TLS engine API is provided for developers wishing to implement their own implementation of TLS, or to adapt a 3rd party TLS implementation to the work with NNG.</p>
<p>Information about the existing TLS engine can be obtained from the functions nng_tls_engine_name(), nng_tls_engine_description(), and nng_tls_engine_fips_mode() functions.</p>
<p>At this time, there is no further documentation on implementing a TLS engine oneself, but existing source code may be a guide. The primary interfaces are located in the &lt;nng/supplemental/tls/engine.h&gt; header file.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_tls_engine_description/">nng_tls_engine_description</a>(3tls), <a href="/docs/linux/man/3-nng_tls_engine_fips_mode/">nng_tls_engine_fips_mode</a>(3tls), <a href="/docs/linux/man/3-nng_tls_engine_name/">nng_tls_engine_name</a>(3tls), nng_tls_config(5), nng(7)</p>
