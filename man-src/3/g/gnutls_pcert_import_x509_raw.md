---

title: "gnutls_pcert_import_x509_raw(3)"
name: "gnutls_pcert_import_x509_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pcert_import_x509_raw/"
description: "gnutls_pcert_import_x509_raw – API function"
---

<p>gnutls_pcert_import_x509_raw – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/abstract.h&gt;
int gnutls_pcert_import_x509_raw(gnutls_pcert_st * pcert, const gnutls_datum_t * cert, gnutls_x509_crt_fmt_t format, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pcert_st * pcert</dt> 
<dd>The pcert structure</dd> 
<dt>const gnutls_datum_t * cert</dt> 
<dd>The raw certificate to be imported</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>The format of the certificate</dd> 
<dt>unsigned int flags</dt> 
<dd>zero for now</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This convenience function will import the given certificate to a <b>gnutls_pcert_st</b> structure. The structure must be deinitialized afterwards using <b>gnutls_pcert_deinit()</b>;</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
