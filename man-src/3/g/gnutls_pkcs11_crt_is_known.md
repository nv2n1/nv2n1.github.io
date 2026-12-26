---

title: "gnutls_pkcs11_crt_is_known(3)"
name: "gnutls_pkcs11_crt_is_known"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs11_crt_is_known/"
description: "gnutls_pkcs11_crt_is_known – API function"
---

<p>gnutls_pkcs11_crt_is_known – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs11.h&gt;
unsigned gnutls_pkcs11_crt_is_known(const char * url, gnutls_x509_crt_t cert, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * url</dt> 
<dd>A PKCS 11 url identifying a token</dd> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>is the certificate to find issuer for</dd> 
<dt>unsigned int flags</dt> 
<dd>Use zero or flags from <b>GNUTLS_PKCS11_OBJ_FLAG</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will check whether the provided certificate is stored in the specified token. This is useful in combination with <b>GNUTLS_PKCS11_OBJ_FLAG_RETRIEVE_TRUSTED</b> or <b>GNUTLS_PKCS11_OBJ_FLAG_RETRIEVE_DISTRUSTED</b>, to check whether a CA is present or a certificate is distrusted in a trust PKCS <b>11</b> module.</p>
<p>This function can be used with a <i>url</i> of &quot;pkcs11:&quot;, and in that case all modules will be searched. To restrict the modules to the marked as trusted in p11-kit use the <b>GNUTLS_PKCS11_OBJ_FLAG_PRESENT_IN_TRUSTED_MODULE</b> flag.</p>
<p>Note that the flag <b>GNUTLS_PKCS11_OBJ_FLAG_RETRIEVE_DISTRUSTED</b> is specific to p11-kit trust modules.</p> <h2>RETURNS</h2>
<p>If the certificate exists non-zero is returned, otherwise zero.</p> <h2>SINCE</h2>
<p>3.3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
