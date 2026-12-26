---

title: "gnutls_pkcs7_import(3)"
name: "gnutls_pkcs7_import"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs7_import/"
description: "gnutls_pkcs7_import – API function"
---

<p>gnutls_pkcs7_import – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs7.h&gt;
int gnutls_pkcs7_import(gnutls_pkcs7_t pkcs7, const gnutls_datum_t * data, gnutls_x509_crt_fmt_t format);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs7_t pkcs7</dt> 
<dd>The data to store the parsed PKCS7.</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>The DER or PEM encoded PKCS7.</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>One of DER or PEM</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given DER or PEM encoded PKCS7 to the native <b>gnutls_pkcs7_t</b> format. The output will be stored in <br/> <i>pkcs7</i> . Any signed data that may be present inside the <i>pkcs7</i> structure, like certificates set by <b>gnutls_pkcs7_set_crt()</b>, will be freed and overwritten by this function.</p>
<p>If the PKCS7 is PEM encoded it should have a header of &quot;PKCS7&quot;.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
