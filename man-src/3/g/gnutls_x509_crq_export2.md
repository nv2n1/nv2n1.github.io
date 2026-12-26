---

title: "gnutls_x509_crq_export2(3)"
name: "gnutls_x509_crq_export2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crq_export2/"
description: "gnutls_x509_crq_export2 – API function"
---

<p>gnutls_x509_crq_export2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crq_export2(gnutls_x509_crq_t crq, gnutls_x509_crt_fmt_t format, gnutls_datum_t * out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crq_t crq</dt> 
<dd>should contain a <b>gnutls_x509_crq_t</b> type</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>the format of output params. One of PEM or DER.</dd> 
<dt>gnutls_datum_t * out</dt> 
<dd>will contain a certificate request PEM or DER encoded</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the certificate request to a PEM or DER encoded PKCS10 structure.</p>
<p>The output buffer is allocated using <b>gnutls_malloc()</b>.</p>
<p>If the structure is PEM encoded, it will have a header of &quot;BEGIN NEW CERTIFICATE REQUEST&quot;.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p>
<p>Since 3.1.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
