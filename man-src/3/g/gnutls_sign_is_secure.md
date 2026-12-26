---

title: "gnutls_sign_is_secure(3)"
name: "gnutls_sign_is_secure"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_sign_is_secure/"
description: "gnutls_sign_is_secure – API function"
---

<p>gnutls_sign_is_secure – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned gnutls_sign_is_secure(gnutls_sign_algorithm_t algorithm);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_sign_algorithm_t algorithm</dt> 
<dd>is a sign algorithm</dd>
</dl> <h2>RETURNS</h2>
<p>Non-zero if the provided signature algorithm is considered to be secure.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
