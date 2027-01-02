---
title: "tls_config_ocsp_require_stapling(3)"
name: "tls_config_ocsp_require_stapling"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_config_ocsp_require_stapling/"
description: "tls_config_ocsp_require_stapling – OCSP configuration for libtls"
---

<p><code>tls_config_ocsp_require_stapling</code> – OCSP configuration for libtls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
void
tls_config_ocsp_require_stapling(struct tls_config *config);</code></pre><h2>DESCRIPTION</h2>
<p><code>tls_config_ocsp_require_stapling</code>() requires that a valid stapled OCSP response be provided during the TLS handshake.</p> <h2>SEE ALSO</h2>
<p>tls_config_add_keypair_file(3), tls_handshake(3), tls_init(3), tls_ocsp_process_response(3)</p> <h2>HISTORY</h2>
<p>These functions appeared in OpenBSD 6.1.</p> <h2>AUTHORS</h2>
<p>Bob Beck &lt;<a href="mailto:beck@openbsd.org">beck@openbsd.org</a>&gt;</p>
