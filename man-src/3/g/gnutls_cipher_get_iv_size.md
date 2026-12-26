---

title: "gnutls_cipher_get_iv_size(3)"
name: "gnutls_cipher_get_iv_size"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_cipher_get_iv_size/"
description: "gnutls_cipher_get_iv_size – API function"
---

<p>gnutls_cipher_get_iv_size – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/crypto.h&gt;
unsigned gnutls_cipher_get_iv_size(gnutls_cipher_algorithm_t algorithm);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_cipher_algorithm_t algorithm</dt> 
<dd>is an encryption algorithm</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns the size of the initialization vector (IV) for the provided algorithm. For algorithms with variable size IV (e.g., AES-CCM), the returned size will be the one used by TLS.</p> <h2>RETURNS</h2>
<p>block size for encryption algorithm.</p> <h2>SINCE</h2>
<p>3.2.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
