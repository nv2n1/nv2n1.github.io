---
title: "tls_config_insecure_noverifyname(3)"
name: "tls_config_insecure_noverifyname"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tls_config_insecure_noverifyname/"
description: "tls_config_verify, tls_config_insecure_noverifycert, tls_config_insecure_noverifyname, tls_config_insecure_noverifytime – insecure TLS configuration"
---

<p><code>tls_config_verify</code>, <code>tls_config_insecure_noverifycert</code>, <code>tls_config_insecure_noverifyname</code>, <code>tls_config_insecure_noverifytime</code> – insecure TLS configuration</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tls.h&gt;
void
tls_config_verify(struct tls_config *config);
void
tls_config_insecure_noverifycert(struct tls_config *config);
void
tls_config_insecure_noverifyname(struct tls_config *config);
void
tls_config_insecure_noverifytime(struct tls_config *config);</code></pre><h2>DESCRIPTION</h2>
<p>These functions disable parts of the normal certificate verification process, resulting in insecure configurations. Be very careful when using them.</p>
<p><code>tls_config_insecure_noverifycert</code>() disables certificate verification and OCSP validation.</p>
<p><code>tls_config_insecure_noverifyname</code>() disables server name verification (client only).</p>
<p><code>tls_config_insecure_noverifytime</code>() disables validity checking of certificates and OCSP validation.</p>
<p><code>tls_config_verify</code>() reenables server name and certificate verification.</p> <h2>SEE ALSO</h2>
<p>tls_client(3), tls_config_ocsp_require_stapling(3), tls_config_set_protocols(3), tls_conn_version(3), tls_connect(3), tls_handshake(3), tls_init(3)</p> <h2>HISTORY</h2>
<p><code>tls_config_verify</code>() appeared in OpenBSD 5.6 and got its final name in OpenBSD 5.7.</p>
<p><code>tls_config_insecure_noverifycert</code>() and <code>tls_config_insecure_noverifyname</code>() appeared in OpenBSD 5.7 and <code>tls_config_insecure_noverifytime</code> in OpenBSD 5.9.</p> <h2>AUTHORS</h2>
<p>Joel Sing &lt;<a href="mailto:jsing@openbsd.org">jsing@openbsd.org</a>&gt; <br/> Ted Unangst &lt;<a href="mailto:tedu@openbsd.org">tedu@openbsd.org</a>&gt;</p>
