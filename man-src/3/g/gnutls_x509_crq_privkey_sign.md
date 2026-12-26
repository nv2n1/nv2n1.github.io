---

title: "gnutls_x509_crq_privkey_sign(3)"
name: "gnutls_x509_crq_privkey_sign"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_privkey_sign/"
description: "gnutls_x509_crq_privkey_sign – API function"
---

<p>gnutls_x509_crq_privkey_sign – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_x509_crq_privkey_sign(gnutls_x509_crq_t crq, gnutls_privkey_t key, gnutls_digest_algorithm_t dig, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>should contain a <b>gnutls_x509_crq_t</b> type</dd> 
<dt>gnutls_privkey_t key</dt> 
<dd>holds a private key</dd> 
<dt>gnutls_digest_algorithm_t dig</dt> 
<dd>The message digest to use, i.e., <b>GNUTLS_DIG_SHA1</b></dd> 
<dt>unsigned int flags</dt> 
<dd>must be 0</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will sign the certificate request with a private key. This must be the same key as the one used in <b>gnutls_x509_crt_set_key()</b> since a certificate request is self signed.</p>
<p>This must be the last step in a certificate request generation since all the previously set parameters are now signed.</p>
<p>A known limitation of this function is, that a newly-signed request will not be fully functional (e.g., for signature verification), until it is exported an re-imported.</p>
<p>After GnuTLS 3.6.1 the value of <i>dig</i> may be <b>GNUTLS_DIG_UNKNOWN</b>, and in that case, a suitable but reasonable for the key algorithm will be selected.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code. <b>GNUTLS_E_ASN1_VALUE_NOT_FOUND</b> is returned if you didn't set all information in the certificate request (e.g., the version using <b>gnutls_x509_crq_set_version()</b>).</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
