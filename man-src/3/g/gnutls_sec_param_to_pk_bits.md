---

title: "gnutls_sec_param_to_pk_bits(3)"
name: "gnutls_sec_param_to_pk_bits"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_sec_param_to_pk_bits/"
description: "gnutls_sec_param_to_pk_bits – API function"
---

<p>gnutls_sec_param_to_pk_bits – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned int gnutls_sec_param_to_pk_bits(gnutls_pk_algorithm_t algo, gnutls_sec_param_t param);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pk_algorithm_t algo</dt> 
<dd>is a public key algorithm</dd> 
<dt>gnutls_sec_param_t param</dt> 
<dd>is a security parameter</dd>
</dl> <h2>DESCRIPTION</h2>
<p>When generating private and public key pairs a difficult question is which size of &quot;bits&quot; the modulus will be in RSA and the group size in DSA. The easy answer is 1024, which is also wrong. This function will convert a human understandable security parameter to an appropriate size for the specific algorithm.</p> <h2>RETURNS</h2>
<p>The number of bits, or (0).</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
