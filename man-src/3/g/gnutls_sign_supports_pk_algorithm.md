---
title: "gnutls_sign_supports_pk_algorithm(3)"
name: "gnutls_sign_supports_pk_algorithm"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_sign_supports_pk_algorithm/"
description: "gnutls_sign_supports_pk_algorithm – API function"
---

<p>gnutls_sign_supports_pk_algorithm – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned gnutls_sign_supports_pk_algorithm(gnutls_sign_algorithm_t sign, gnutls_pk_algorithm_t pk);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_sign_algorithm_t sign</dt> 
<dd>is a signature algorithm</dd> 
<dt>gnutls_pk_algorithm_t pk</dt> 
<dd>is a public key algorithm</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns non-zero if the public key algorithm corresponds to the given signature algorithm. That is, if that signature can be generated from the given private key algorithm.</p> <h2>SINCE</h2>
<p>3.6.0</p> <h2>RETURNS</h2>
<p>return non-zero when the provided algorithms are compatible.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
