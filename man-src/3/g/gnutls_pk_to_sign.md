---

title: "gnutls_pk_to_sign(3)"
name: "gnutls_pk_to_sign"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_pk_to_sign/"
description: "gnutls_pk_to_sign – API function"
---

<p>gnutls_pk_to_sign – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_sign_algorithm_t gnutls_pk_to_sign(gnutls_pk_algorithm_t pk, gnutls_digest_algorithm_t hash);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_pk_algorithm_t pk</dt> 
<dd>is a public key algorithm</dd> 
<dt>gnutls_digest_algorithm_t hash</dt> 
<dd>a hash algorithm</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function maps public key and hash algorithms combinations to signature algorithms.</p> <h2>RETURNS</h2>
<p>return a <b>gnutls_sign_algorithm_t</b> value, or <b>GNUTLS_SIGN_UNKNOWN</b> on error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
