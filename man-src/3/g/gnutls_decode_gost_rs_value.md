---
title: "gnutls_decode_gost_rs_value(3)"
name: "gnutls_decode_gost_rs_value"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_decode_gost_rs_value/"
description: "gnutls_decode_gost_rs_value – API function"
---

<p>gnutls_decode_gost_rs_value – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
int gnutls_decode_gost_rs_value(const gnutls_datum_t * sig_value, gnutls_datum_t * r, gnutls_datum_t * s);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * sig_value</dt> 
<dd>will holds a GOST signature according to RFC 4491 section 2.2.2</dd> 
<dt>gnutls_datum_t * r</dt> 
<dd>will contain the r value</dd> 
<dt>gnutls_datum_t * s</dt> 
<dd>will contain the s value</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will decode the provided <i>sig_value</i> , into <i>r</i> and <i>s</i> elements. See RFC 4491 section 2.2.2 for the format of signature value.</p>
<p>The output values may be padded with a zero byte to prevent them from being interpreted as negative values. The value should be deallocated using <b>gnutls_free()</b>.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
