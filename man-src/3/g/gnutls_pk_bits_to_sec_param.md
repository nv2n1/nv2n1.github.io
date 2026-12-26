---

title: "gnutls_pk_bits_to_sec_param(3)"
name: "gnutls_pk_bits_to_sec_param"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pk_bits_to_sec_param/"
description: "gnutls_pk_bits_to_sec_param – API function"
---

<p>gnutls_pk_bits_to_sec_param – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_sec_param_t gnutls_pk_bits_to_sec_param(gnutls_pk_algorithm_t algo, unsigned int bits);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pk_algorithm_t algo</dt> 
<dd>is a public key algorithm</dd> 
<dt>unsigned int bits</dt> 
<dd>is the number of bits</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is the inverse of <b>gnutls_sec_param_to_pk_bits()</b>. Given an algorithm and the number of bits, it will return the security parameter. This is a rough indication.</p> <h2>RETURNS</h2>
<p>The security parameter.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
