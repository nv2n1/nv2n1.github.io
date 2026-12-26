---

title: "gnutls_pkcs7_set_crt(3)"
name: "gnutls_pkcs7_set_crt"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs7_set_crt/"
description: "gnutls_pkcs7_set_crt – API function"
---

<p>gnutls_pkcs7_set_crt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs7.h&gt;
int gnutls_pkcs7_set_crt(gnutls_pkcs7_t pkcs7, gnutls_x509_crt_t crt);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs7_t pkcs7</dt> 
<dd>The pkcs7 type</dd> 
<dt>gnutls_x509_crt_t crt</dt> 
<dd>the certificate to be copied.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will add a parsed certificate to the PKCS7 or RFC2630 certificate set. This is a wrapper function over <b>gnutls_pkcs7_set_crt_raw()</b> .</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
