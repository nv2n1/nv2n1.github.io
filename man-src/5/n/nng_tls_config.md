---
title: "nng_tls_config(5)"
name: "nng_tls_config"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_tls_config/"
description: "nng_tls_config – TLS configuration object"
---

<p>nng_tls_config – TLS configuration object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/supplemental/tls/tls.h&gt;
typedef struct nng_tls_config nng_tls_config;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_tls_config represents a single TLS configuration object, which can be used to configure TLS servers and clients.</p>
<p>Configuration data includes details such as certificate chains used for validation of remote peers, local key and certificate material, server names, and so forth. Additionally, a configuration can be used either in client mode, or in server mode.</p>
<p>Configuration objects may be shared, and are reference counted. However once a configuration is used, it enters a read-only state that precludes further modifications to the configuration.</p>
<p>Messages are allocated using the nng_tls_config_alloc() function, and are deallocated using the nng_tls_config_free() function.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_tls_config_alloc/">nng_tls_config_alloc</a>(3tls), <a href="/docs/linux/man/3-nng_tls_config_auth_mode/">nng_tls_config_auth_mode</a>(3tls), <a href="/docs/linux/man/3-nng_tls_config_ca_chain/">nng_tls_config_ca_chain</a>(3tls), <a href="/docs/linux/man/3-nng_tls_config_own_cert/">nng_tls_config_own_cert</a>(3tls), <a href="/docs/linux/man/3-nng_tls_config_free/">nng_tls_config_free</a>(3tls), <a href="/docs/linux/man/3-nng_tls_config_hold/">nng_tls_config_hold</a>(3tls), <a href="/docs/linux/man/3-nng_tls_config_server_name/">nng_tls_config_server_name</a>(3tls), nng(7)</p>
