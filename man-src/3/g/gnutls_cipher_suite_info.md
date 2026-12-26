---

title: "gnutls_cipher_suite_info(3)"
name: "gnutls_cipher_suite_info"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_cipher_suite_info/"
description: "gnutls_cipher_suite_info – API function"
---

<p>gnutls_cipher_suite_info – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const char * gnutls_cipher_suite_info(size_t idx, unsigned char * cs_id, gnutls_kx_algorithm_t * kx, gnutls_cipher_algorithm_t * cipher, gnutls_mac_algorithm_t * mac, gnutls_protocol_t * min_version);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>size_t idx</dt> 
<dd>index of cipher suite to get information about, starts on 0.</dd> 
<dt>unsigned char * cs_id</dt> 
<dd>output buffer with room for 2 bytes, indicating cipher suite value</dd> 
<dt>gnutls_kx_algorithm_t * kx</dt> 
<dd>output variable indicating key exchange algorithm, or <b>NULL</b>.</dd> 
<dt>gnutls_cipher_algorithm_t * cipher</dt> 
<dd>output variable indicating cipher, or <b>NULL</b>.</dd> 
<dt>gnutls_mac_algorithm_t * mac</dt> 
<dd>output variable indicating MAC algorithm, or <b>NULL</b>.</dd> 
<dt>gnutls_protocol_t * min_version</dt> 
<dd>output variable indicating TLS protocol version, or <b>NULL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get information about supported cipher suites. Use the function iteratively to get information about all supported cipher suites. Call with idx=0 to get information about first cipher suite, then idx=1 and so on until the function returns NULL.</p> <h2>RETURNS</h2>
<p>the name of <i>idx</i> cipher suite, and set the information about the cipher suite in the output variables. If <i>idx</i> is out of bounds, <b>NULL</b> is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
