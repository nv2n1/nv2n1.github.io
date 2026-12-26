---

title: "gnutls_cipher_list(3)"
name: "gnutls_cipher_list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_cipher_list/"
description: "gnutls_cipher_list – API function"
---

<p>gnutls_cipher_list – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const gnutls_cipher_algorithm_t * gnutls_cipher_list( void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt> void</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Get a list of supported cipher algorithms. Note that not necessarily all ciphers are supported as TLS cipher suites. For example, DES is not supported as a cipher suite, but is supported for other purposes (e.g., PKCS<b>8</b> or similar).</p>
<p>This function is not thread safe.</p> <h2>RETURNS</h2>
<p>a (0)-terminated list of <b>gnutls_cipher_algorithm_t</b> integers indicating the available ciphers.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
