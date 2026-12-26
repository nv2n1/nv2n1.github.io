---

title: "gnutls_x509_crt_set_crq(3)"
name: "gnutls_x509_crt_set_crq"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_crq/"
description: "gnutls_x509_crt_set_crq – API function"
---

<p>gnutls_x509_crt_set_crq – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_crq(gnutls_x509_crt_t crt, gnutls_x509_crq_t crq);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>a certificate of type <b>gnutls_x509_crt_t</b></dd> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>holds a certificate request</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the name and public parameters as well as the extensions from the given certificate request to the certificate. Only RSA keys are currently supported.</p>
<p>Note that this function will only set the <i>crq</i> if it is self signed and the signature is correct. See <b>gnutls_x509_crq_sign2()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
