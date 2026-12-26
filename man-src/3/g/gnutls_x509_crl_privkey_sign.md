---

title: "gnutls_x509_crl_privkey_sign(3)"
name: "gnutls_x509_crl_privkey_sign"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_privkey_sign/"
description: "gnutls_x509_crl_privkey_sign – API function"
---

<p>gnutls_x509_crl_privkey_sign – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_x509_crl_privkey_sign(gnutls_x509_crl_t crl, gnutls_x509_crt_t issuer, gnutls_privkey_t issuer_key, gnutls_digest_algorithm_t dig, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_t crl</dt> 
<dd>should contain a gnutls_x509_crl_t type</dd> 
<dt>gnutls_x509_crt_t issuer</dt> 
<dd>is the certificate of the certificate issuer</dd> 
<dt>gnutls_privkey_t issuer_key</dt> 
<dd>holds the issuer's private key</dd> 
<dt>gnutls_digest_algorithm_t dig</dt> 
<dd>The message digest to use. GNUTLS_DIG_SHA256 is the safe choice unless you know what you're doing.</dd> 
<dt>unsigned int flags</dt> 
<dd>must be 0</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will sign the CRL with the issuer's private key, and will copy the issuer's information into the CRL.</p>
<p>This must be the last step in a certificate CRL since all the previously set parameters are now signed.</p>
<p>A known limitation of this function is, that a newly-signed CRL will not be fully functional (e.g., for signature verification), until it is exported an re-imported.</p>
<p>After GnuTLS 3.6.1 the value of <i>dig</i> may be <b>GNUTLS_DIG_UNKNOWN</b>, and in that case, a suitable but reasonable for the key algorithm will be selected.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p>
<p>Since 2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
