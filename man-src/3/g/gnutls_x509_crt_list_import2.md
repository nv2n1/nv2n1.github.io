---

title: "gnutls_x509_crt_list_import2(3)"
name: "gnutls_x509_crt_list_import2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_list_import2/"
description: "gnutls_x509_crt_list_import2 – API function"
---

<p>gnutls_x509_crt_list_import2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_list_import2(gnutls_x509_crt_t ** certs, unsigned int * size, const gnutls_datum_t * data, gnutls_x509_crt_fmt_t format, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t ** certs</dt> 
<dd>Will hold the parsed certificate list.</dd> 
<dt>unsigned int * size</dt> 
<dd>It will contain the size of the list.</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>The PEM encoded certificate.</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>One of DER or PEM.</dd> 
<dt>unsigned int flags</dt> 
<dd>must be (0) or an OR'd sequence of gnutls_certificate_import_flags.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given PEM encoded certificate list to the native gnutls_x509_crt_t format. The output will be stored in <i>certs</i> which will be allocated and initialized.</p>
<p>If the Certificate is PEM encoded it should have a header of &quot;X509 CERTIFICATE&quot;, or &quot;CERTIFICATE&quot;.</p>
<p>To deinitialize <i>certs</i> , you need to deinitialize each crt structure independently, and use <b>gnutls_free()</b> at <i>certs</i> .</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
