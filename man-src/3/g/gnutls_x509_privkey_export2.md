---

title: "gnutls_x509_privkey_export2(3)"
name: "gnutls_x509_privkey_export2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_privkey_export2/"
description: "gnutls_x509_privkey_export2 – API function"
---

<p>gnutls_x509_privkey_export2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_privkey_export2(gnutls_x509_privkey_t key, gnutls_x509_crt_fmt_t format, gnutls_datum_t * out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_privkey_t key</dt> 
<dd>Holds the key</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>the format of output params. One of PEM or DER.</dd> 
<dt>gnutls_datum_t * out</dt> 
<dd>will contain a private key PEM or DER encoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the private key to a PKCS<b>1</b> structure for RSA or RSA-PSS keys, and integer sequence for DSA keys. Other keys types will be exported in PKCS<b>8</b> form.</p>
<p>The output buffer is allocated using <b>gnutls_malloc()</b>.</p>
<p>It is recommended to use <b>gnutls_x509_privkey_export2_pkcs8()</b> instead of this function, when a consistent output format is required.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p>
<p>Since 3.1.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
