---

title: "gnutls_x509_crt_export(3)"
name: "gnutls_x509_crt_export"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_export/"
description: "gnutls_x509_crt_export – API function"
---

<p>gnutls_x509_crt_export – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_export(gnutls_x509_crt_t cert, gnutls_x509_crt_fmt_t format, void * output_data, size_t * output_data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>Holds the certificate</dd> 
<dt>gnutls_x509_crt_fmt_t format</dt> 
<dd>the format of output params. One of PEM or DER.</dd> 
<dt>void * output_data</dt> 
<dd>will contain a certificate PEM or DER encoded</dd> 
<dt>size_t * output_data_size</dt> 
<dd>holds the size of output_data (and will be replaced by the actual size of parameters)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will export the certificate to DER or PEM format.</p>
<p>If the buffer provided is not long enough to hold the output, then *output_data_size is updated and GNUTLS_E_SHORT_MEMORY_BUFFER will be returned.</p>
<p>If the structure is PEM encoded, it will have a header of &quot;BEGIN CERTIFICATE&quot;.</p> <h2>RETURNS</h2>
<p>In case of failure a negative error code will be returned, and 0 on success.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
