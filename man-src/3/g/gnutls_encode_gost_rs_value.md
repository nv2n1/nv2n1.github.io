---
title: "gnutls_encode_gost_rs_value(3)"
name: "gnutls_encode_gost_rs_value"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_encode_gost_rs_value/"
description: "gnutls_encode_gost_rs_value – API function"
---

<p>gnutls_encode_gost_rs_value – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_encode_gost_rs_value(gnutls_datum_t * sig_value, const gnutls_datum_t * r, const gnutls_datum_t * s);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_datum_t * sig_value</dt> 
<dd>will hold a GOST signature according to RFC 4491 section 2.2.2</dd> 
<dt>const gnutls_datum_t * r</dt> 
<dd>must contain the r value</dd> 
<dt>const gnutls_datum_t * s</dt> 
<dd>must contain the s value</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will encode the provided r and s values, into binary representation according to RFC 4491 section 2.2.2, used for GOST R 34.10-2001 (and thus also for GOST R 34.10-2012) signatures.</p>
<p>The output value should be deallocated using <b>gnutls_free()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
