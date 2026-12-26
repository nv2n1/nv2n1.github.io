---

title: "gnutls_pkcs12_import(3)"
name: "gnutls_pkcs12_import"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pkcs12_import/"
description: "gnutls_pkcs12_import – API function"
---

<p>gnutls_pkcs12_import – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/pkcs12.h&gt;
int gnutls_pkcs12_import(gnutls_pkcs12_t pkcs12, const gnutls_datum_t * data, gnutls_x509_crt_fmt_t format, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pkcs12_t pkcs12</dt> 
<dd>The data to store the parsed PKCS12.</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>The DER or PEM encoded PKCS12.</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>One of DER or PEM</dd> 
<dt>unsigned int flags</dt> 
<dd>an ORed sequence of gnutls_privkey_pkcs8_flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given DER or PEM encoded PKCS12 to the native gnutls_pkcs12_t format. The output will be stored in 'pkcs12'.</p>
<p>If the PKCS12 is PEM encoded it should have a header of &quot;PKCS12&quot;.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
