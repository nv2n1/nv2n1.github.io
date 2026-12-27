---
title: "ne_ssl_trust_default_ca(3)"
name: "ne_ssl_trust_default_ca"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_trust_default_ca/"
description: "ne_ssl_trust_cert, ne_ssl_trust_default_ca – functions to indicate that certificates are trusted"
---

<p>ne_ssl_trust_cert, ne_ssl_trust_default_ca – functions to indicate that certificates are trusted</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_session.h&gt;
void ne_ssl_trust_cert(ne_session *session, const ne_ssl_certificate *cert);
void ne_ssl_trust_default_ca(ne_session *session);</code></pre><h2>DESCRIPTION</h2>
<p>To indicate that a given certificate is trusted by the user, the certificate object can be passed to <b>ne_ssl_trust_cert</b>. The certificate object is duplicated internally and can subsequently be destroyed.</p>
<p>The SSL library in use by neon may include a default set of CA certificates; calling the <b>ne_ssl_trust_default_ca</b> function will indicate that these CAs are trusted by the user.</p> <h2>EXAMPLES</h2>
<p>Load the CA certificate stored in /path/to/cacert.pem:</p>
 <pre>ne_session *sess = ne_session_create(...);
ne_ssl_certificate *cert = ne_ssl_cert_read(&quot;/path/to/cacert.pem&quot;);
if (cert) {
   ne_ssl_trust_cert(sess, cert);
   ne_ssl_cert_free(cert);
} else {
   printf(&quot;Could not load CA cert: %s\n&quot;, ne_get_error(sess));
}</pre> <h2>HISTORY</h2>
<p><b>ne_ssl_trust_default_ca</b> is not safe to call for non-SSL sessions versions of neon before 0.33.0. In 0.33.0 and later, this function is a no-op for non-SSL sessions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_ssl_cert_read/">ne_ssl_cert_read</a></b>(3), <b><a href="/docs/linux/man/3-ne_ssl_cert_import/">ne_ssl_cert_import</a></b>(3), <b><a href="/docs/linux/man/3-ne_ssl_cert_free/">ne_ssl_cert_free</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
