---

title: "gnutls_x509_trust_list_get_issuer(3)"
name: "gnutls_x509_trust_list_get_issuer"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_trust_list_get_issuer/"
description: "gnutls_x509_trust_list_get_issuer – API function"
---

<p>gnutls_x509_trust_list_get_issuer – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_trust_list_get_issuer(gnutls_x509_trust_list_t list, gnutls_x509_crt_t cert, gnutls_x509_crt_t * issuer, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_trust_list_t list</dt> 
<dd>The list</dd> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>is the certificate to find issuer for</dd> 
<dt>gnutls_x509_crt_t * issuer</dt> 
<dd>Will hold the issuer if any. Should be treated as constant unless <b>GNUTLS_TL_GET_COPY</b> is set in <i>flags</i> .</dd> 
<dt>unsigned int flags</dt> 
<dd>flags from <b>gnutls_trust_list_flags_t</b> (<b>GNUTLS_TL_GET_COPY</b> is applicable)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will find the issuer of the given certificate. If the flag <b>GNUTLS_TL_GET_COPY</b> is specified a copy of the issuer will be returned which must be freed using <b>gnutls_x509_crt_deinit()</b>. In that case the provided <i>issuer</i> must not be initialized.</p>
<p>Note that the flag <b>GNUTLS_TL_GET_COPY</b> is required for this function to work with PKCS<b>11</b> trust lists in a thread-safe way.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
