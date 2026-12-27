---
title: "ne_ssl_cert_signedby(3)"
name: "ne_ssl_cert_signedby"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_cert_signedby/"
description: "ne_ssl_cert_identity, ne_ssl_cert_signedby, ne_ssl_cert_issuer, ne_ssl_cert_subject – functions to access certificate properties"
---

<p>ne_ssl_cert_identity, ne_ssl_cert_signedby, ne_ssl_cert_issuer, ne_ssl_cert_subject – functions to access certificate properties</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_ssl.h&gt;
const char *ne_ssl_cert_identity(const ne_ssl_certificate *cert);
const ne_ssl_certificate *ne_ssl_cert_signedby(const ne_ssl_certificate *cert);
const ne_ssl_dname *ne_ssl_cert_subject(const ne_ssl_certificate *cert);
const ne_ssl_dname *ne_ssl_cert_issuer(const ne_ssl_certificate *cert);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>ne_ssl_cert_identity</b> retrieves the “identity” of a certificate; for an SSL server certificate, this will be the hostname for which the certificate was issued. In PKI parlance, the identity is the <i>common name</i> attribute of the distinguished name of the certificate subject.</p>
<p>The functions <b>ne_ssl_cert_subject</b> and <b>ne_ssl_cert_issuer</b> can be used to access the objects representing the distinguished name of the subject and of the issuer of a certificate, respectively.</p>
<p>If a certificate object is part of a certificate chain, then <b>ne_ssl_cert_signedby</b> can be used to find the certificate which signed a particular certificate. For a self-signed certificate or a certificate for which the full chain is not available, this function will return NULL.</p> <h2>RETURN VALUE</h2>
<p><b>ne_ssl_cert_issuer</b> and <b>ne_ssl_cert_subject</b> are guaranteed to never return NULL. <b>ne_ssl_cert_identity</b> may return NULL if the certificate has no specific “identity”. <b>ne_ssl_cert_signedby</b> may return NULL as covered above.</p> <h2>EXAMPLES</h2>
<p>The following function could be used to display information about a given certificate:</p>
 <pre>void dump_cert(const ne_ssl_certificate *cert) {
  const char *id = ne_ssl_cert_identity(cert);
  char *dn;
  if (id) 
    printf(&quot;Certificate was issued for '%s'.\n&quot;, id);
  dn = ne_ssl_readable_dname(ne_ssl_cert_subject(cert));
  printf(&quot;Subject: %s\n&quot;, dn);
  free(dn);
  dn = ne_ssl_readable_dname(ne_ssl_cert_issuer(cert));
  printf(&quot;Issuer: %s\n&quot;, dn);
  free(dn);
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_ssl_cert_cmp/">ne_ssl_cert_cmp</a></b>(3), <b><a href="/docs/linux/man/3-ne_ssl_readable_dname/">ne_ssl_readable_dname</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
