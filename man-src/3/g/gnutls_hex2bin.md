---

title: "gnutls_hex2bin(3)"
name: "gnutls_hex2bin"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_hex2bin/"
description: "gnutls_hex2bin – API function"
---

<p>gnutls_hex2bin – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_hex2bin(const char * hex_data, size_t hex_size, void * bin_data, size_t * bin_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * hex_data</dt> 
<dd>string with data in hex format</dd> 
<dt>size_t hex_size</dt> 
<dd>size of hex data</dd> 
<dt>void * bin_data</dt> 
<dd>output array with binary data</dd> 
<dt>size_t * bin_size</dt> 
<dd>when calling should hold maximum size of <i>bin_data</i> , on return will hold actual length of <i>bin_data</i> .</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a buffer with hex data to binary data. This function unlike <b>gnutls_hex_decode()</b> can parse hex data with separators between numbers. That is, it ignores any non-hex characters.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>2.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
