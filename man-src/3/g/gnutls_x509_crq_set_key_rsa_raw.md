---

title: "gnutls_x509_crq_set_key_rsa_raw(3)"
name: "gnutls_x509_crq_set_key_rsa_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_set_key_rsa_raw/"
description: "gnutls_x509_crq_set_key_rsa_raw – API function"
---

<p>gnutls_x509_crq_set_key_rsa_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_set_key_rsa_raw(gnutls_x509_crq_t crq, const gnutls_datum_t * m, const gnutls_datum_t * e);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>should contain a <b>gnutls_x509_crq_t</b> type</dd> 
<dt>const gnutls_datum_t * m</dt> 
<dd>holds the modulus</dd> 
<dt>const gnutls_datum_t * e</dt> 
<dd>holds the public exponent</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the public parameters from the given private key to the request. Only RSA keys are currently supported.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>2.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
