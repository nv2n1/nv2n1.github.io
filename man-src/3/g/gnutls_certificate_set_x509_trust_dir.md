---

title: "gnutls_certificate_set_x509_trust_dir(3)"
name: "gnutls_certificate_set_x509_trust_dir"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_certificate_set_x509_trust_dir/"
description: "gnutls_certificate_set_x509_trust_dir – API function"
---

<p>gnutls_certificate_set_x509_trust_dir – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_certificate_set_x509_trust_dir(gnutls_certificate_credentials_t cred, const char * ca_dir, gnutls_x509_crt_fmt_t type);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_certificate_credentials_t cred</dt> 
<dd>is a <b>gnutls_certificate_credentials_t</b> type.</dd> 
<dt>const char * ca_dir</dt> 
<dd>is a directory containing the list of trusted CAs (DER or PEM list)</dd> 
<dt>gnutls_x509_crt_fmt_t type</dt> 
<dd>is PEM or DER</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function adds the trusted CAs present in the directory in order to verify client or server certificates. This function is identical to <b>gnutls_certificate_set_x509_trust_file()</b> but loads all certificates in a directory.</p> <h2>RETURNS</h2>
<p>the number of certificates processed</p> <h2>SINCE</h2>
<p>3.3.6</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
