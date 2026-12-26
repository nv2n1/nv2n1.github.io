---

title: "gnutls_certificate_set_x509_system_trust(3)"
name: "gnutls_certificate_set_x509_system_trust"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_x509_system_trust/"
description: "gnutls_certificate_set_x509_system_trust – API function"
---

<p>gnutls_certificate_set_x509_system_trust – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_x509_system_trust(gnutls_certificate_credentials_t cred);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t cred</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function adds the system's default trusted CAs in order to verify client or server certificates.</p>
<p>In the case the system is currently unsupported <b>GNUTLS_E_UNIMPLEMENTED_FEATURE</b> is returned.</p> <h2>RETURNS</h2>
<p>the number of certificates processed or a negative error code on error.</p> <h2>SINCE</h2>
<p>3.0.20</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
