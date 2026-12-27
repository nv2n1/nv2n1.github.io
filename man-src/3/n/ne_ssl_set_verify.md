---
title: "ne_ssl_set_verify(3)"
name: "ne_ssl_set_verify"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_set_verify/"
description: "ne_ssl_set_verify – register an SSL certificate verification callback"
---

<p>ne_ssl_set_verify – register an SSL certificate verification callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_session.h&gt;
typedef int ne_ssl_verify_fn(void *userdata, int failures, const ne_ssl_certificate *cert);
void ne_ssl_set_verify(ne_session *session, ne_ssl_verify_fn verify_fn, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>To enable manual SSL certificate verification, a callback can be registered using <b>ne_ssl_set_verify</b>. If such a callback is not registered, when a connection is established to an SSL server which does not present a certificate signed by a trusted CA (see <b><a href="/docs/linux/man/3-ne_ssl_trust_cert/">ne_ssl_trust_cert</a></b>(3)), or if the certificate presented is invalid in some way, the connection will fail.</p>
<p>When the callback is invoked, the <i>failures</i> parameter gives a bitmask indicating in what way the automatic certificate verification failed. The value is equal to the bit-wise OR of one or more of the following constants (and is guaranteed to be non-zero):</p>
<p><b>NE_SSL_NOTYETVALID</b></p>
<p>The certificate is not yet valid.</p>
<p><b>NE_SSL_EXPIRED</b></p>
<p>The certificate has expired.</p>
<p><b>NE_SSL_IDMISMATCH</b></p>
<p>The hostname used for the session does not match the hostname to which the certificate was issued.</p>
<p><b>NE_SSL_UNTRUSTED</b></p>
<p>The Certificate Authority which signed the certificate is not trusted.</p>
<p>Note that if either of the <b>NE_SSL_IDMISMATCH</b> or <b>NE_SSL_UNTRUSTED</b> failures is given, the connection may have been intercepted by a third party, and must not be presumed to be “secure”.</p>
<p>The <i>cert</i> parameter passed to the callback represents the certificate which was presented by the server. If the server presented a chain of certificates, the chain can be accessed using <b><a href="/docs/linux/man/3-ne_ssl_cert_signedby/">ne_ssl_cert_signedby</a></b>(3). The <i>cert</i> object given is not valid after the callback returns.</p> <h2>RETURN VALUE</h2>
<p>The verification callback must return zero to indicate that the certificate should be trusted; and non-zero otherwise (in which case, the connection will fail).</p> <h2>EXAMPLES</h2>
<p>The following code implements an example verification callback, using the <b>dump_cert</b> function from <b><a href="/docs/linux/man/3-ne_ssl_cert_subject/">ne_ssl_cert_subject</a></b>(3) to display certification information. Notice that the hostname of the server used for the session is passed as the <i>userdata</i> parameter to the callback.</p>
 <pre>static int
my_verify(void *userdata, int failures, const ne_ssl_certificate *cert)
{
  const char *hostname = userdata;
  dump_cert(cert);
  puts(&quot;Certificate verification failed - the connection may have been &quot;
       &quot;intercepted by a third party!&quot;);
  if (failures &amp; NE_SSL_IDMISMATCH) { 
    const char *id = ne_ssl_cert_identity(cert);
    if (id) 
      printf(&quot;Server certificate was issued to '%s' not '%s'.\n&quot;,
             id, hostname);
    else
      printf(&quot;The certificate was not issued for '%s'\n&quot;, hostname);
  }
  if (failures &amp; NE_SSL_UNTRUSTED)
    puts(&quot;The certificate is not signed by a trusted Certificate Authority.&quot;);
  /* ... check for validity failures ... */
  if (prompt_user())
    return 1; /* fail verification */
  else
    return 0; /* trust the certificate anyway */
}
int
main(...)
{
  ne_session *sess = ne_session_create(&quot;https&quot;, &quot;some.host.name&quot;, 443);
  ne_ssl_set_verify(sess, my_verify, &quot;some.host.name&quot;);
  ...
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_ssl_trust_cert/">ne_ssl_trust_cert</a></b>(3), <b><a href="/docs/linux/man/3-ne_ssl_readable_dname/">ne_ssl_readable_dname</a></b>(3), <b><a href="/docs/linux/man/3-ne_ssl_cert_subject/">ne_ssl_cert_subject</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
