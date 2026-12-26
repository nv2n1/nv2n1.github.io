---

title: "gnutls_cipher_suite_get_name(3)"
name: "gnutls_cipher_suite_get_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_cipher_suite_get_name/"
description: "gnutls_cipher_suite_get_name – API function"
---

<p>gnutls_cipher_suite_get_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const char * gnutls_cipher_suite_get_name(gnutls_kx_algorithm_t kx_algorithm, gnutls_cipher_algorithm_t cipher_algorithm, gnutls_mac_algorithm_t mac_algorithm);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_kx_algorithm_t kx_algorithm</dt> 
<dd>is a Key exchange algorithm</dd> 
<dt>gnutls_cipher_algorithm_t cipher_algorithm</dt> 
<dd>is a cipher algorithm</dd> 
<dt>gnutls_mac_algorithm_t mac_algorithm</dt> 
<dd>is a MAC algorithm</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns the ciphersuite name under TLS1.2 or earlier versions when provided with individual algorithms. The full cipher suite name must be prepended by TLS or SSL depending of the protocol in use.</p>
<p>To get a description of the current ciphersuite across versions, it is recommended to use <b>gnutls_session_get_desc()</b>.</p> <h2>RETURNS</h2>
<p>a string that contains the name of a TLS cipher suite, specified by the given algorithms, or <b>NULL</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
