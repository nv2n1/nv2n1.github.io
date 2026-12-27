---
title: "gnutls_hex_encode2(3)"
name: "gnutls_hex_encode2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hex_encode2/"
description: "gnutls_hex_encode2 – API function"
---

<p>gnutls_hex_encode2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_hex_encode2(const gnutls_datum_t * data, gnutls_datum_t * result);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const gnutls_datum_t * data</dt> 
<dd>contain the raw data</dd> 
<dt>gnutls_datum_t * result</dt> 
<dd>the result in an allocated string</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will convert the given data to printable data, using the hex encoding, as used in the PSK password files.</p>
<p>Note that the size of the result does NOT include the null terminator.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
