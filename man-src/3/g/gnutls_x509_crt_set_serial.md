---

title: "gnutls_x509_crt_set_serial(3)"
name: "gnutls_x509_crt_set_serial"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_x509_crt_set_serial/"
description: "gnutls_x509_crt_set_serial – API function"
---

<p>gnutls_x509_crt_set_serial – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/x509.h&gt;
int gnutls_x509_crt_set_serial(gnutls_x509_crt_t cert, const void * serial, size_t serial_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_x509_crt_t cert</dt> 
<dd>a certificate of type <b>gnutls_x509_crt_t</b></dd> 
<dt>const void * serial</dt> 
<dd>The serial number</dd> 
<dt>size_t serial_size</dt> 
<dd>Holds the size of the serial field.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the X.509 certificate's serial number. While the serial number is an integer, it is often handled as an opaque field by several CAs. For this reason this function accepts any kind of data as a serial number. To be consistent with the X.509/PKIX specifications the provided <i>serial</i> should be a big-endian positive number (i.e. its leftmost bit should be zero).</p>
<p>The size of the serial is restricted to 20 bytes maximum by RFC5280. This function allows writing more than 20 bytes but the generated certificates in that case may be rejected by other implementations.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
