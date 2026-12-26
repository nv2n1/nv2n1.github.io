---

title: "gnutls_certificate_set_x509_trust_file(3)"
name: "gnutls_certificate_set_x509_trust_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_x509_trust_file/"
description: "gnutls_certificate_set_x509_trust_file – API function"
---

<p>gnutls_certificate_set_x509_trust_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_x509_trust_file(gnutls_certificate_credentials_t cred, const char * cafile, gnutls_x509_crt_fmt_t type);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t cred</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>const char * cafile</dt> 
<dd>is a file containing the list of trusted CAs (DER or PEM list)</dd> 
<dt>gnutls_x509_crt_fmt_t type</dt> 
<dd>is PEM or DER</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function adds the trusted CAs in order to verify client or server certificates. In case of a client this is not required to be called if the certificates are not verified using <b>gnutls_certificate_verify_peers2()</b>. This function may be called multiple times.</p>
<p>In case of a server the names of the CAs set here will be sent to the client if a certificate request is sent. This can be disabled using <b>gnutls_certificate_send_x509_rdn_sequence()</b>.</p>
<p>This function can also accept URLs. In that case it will import all certificates that are marked as trusted. Note that the supported URLs are the ones indicated by <b>gnutls_url_is_supported()</b>.</p> <h2>RETURNS</h2>
<p>the number of certificates processed</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
