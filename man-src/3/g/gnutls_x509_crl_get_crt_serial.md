---

title: "gnutls_x509_crl_get_crt_serial(3)"
name: "gnutls_x509_crl_get_crt_serial"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_get_crt_serial/"
description: "gnutls_x509_crl_get_crt_serial – API function"
---

<p>gnutls_x509_crl_get_crt_serial – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crl_get_crt_serial(gnutls_x509_crl_t crl, unsigned indx, unsigned char * serial, size_t * serial_size, time_t * t);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_t crl</dt> 
<dd>should contain a <b>gnutls_x509_crl_t</b> type</dd> 
<dt>unsigned indx</dt> 
<dd>the index of the certificate to extract (starting from 0)</dd> 
<dt>unsigned char * serial</dt> 
<dd>where the serial number will be copied</dd> 
<dt>size_t * serial_size</dt> 
<dd>initially holds the size of serial</dd> 
<dt>time_t * t</dt> 
<dd>if non null, will hold the time this certificate was revoked</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will retrieve the serial number of the specified, by the index, revoked certificate.</p>
<p>Note that this function will have performance issues in large sequences of revoked certificates. In that case use <b>gnutls_x509_crl_iter_crt_serial()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
