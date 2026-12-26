---

title: "gnutls_x509_crl_set_crt_serial(3)"
name: "gnutls_x509_crl_set_crt_serial"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crl_set_crt_serial/"
description: "gnutls_x509_crl_set_crt_serial – API function"
---

<p>gnutls_x509_crl_set_crt_serial – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crl_set_crt_serial(gnutls_x509_crl_t crl, const void * serial, size_t serial_size, time_t revocation_time);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crl_t crl</dt> 
<dd>should contain a gnutls_x509_crl_t type</dd> 
<dt>const void * serial</dt> 
<dd>The revoked certificate's serial number</dd> 
<dt>size_t serial_size</dt> 
<dd>Holds the size of the serial field.</dd> 
<dt>time_t revocation_time</dt> 
<dd>The time this certificate was revoked</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set a revoked certificate's serial number to the CRL.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
