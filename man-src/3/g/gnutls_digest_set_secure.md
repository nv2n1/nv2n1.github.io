---
title: "gnutls_digest_set_secure(3)"
name: "gnutls_digest_set_secure"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_digest_set_secure/"
description: "gnutls_digest_set_secure – API function"
---

<p>gnutls_digest_set_secure – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_digest_set_secure(gnutls_digest_algorithm_t dig, unsigned int secure);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_digest_algorithm_t dig</dt> 
<dd>is a digest algorithm</dd> 
<dt>unsigned int secure</dt> 
<dd>whether to mark the digest algorithm secure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Modify the previous system wide setting that marked <i>dig</i> as secure or insecure. This only has effect when the algorithm is enabled through the allowlisting mode in the configuration file, or when the setting is modified with a prior call to this function.</p> <h2>SINCE</h2>
<p>3.7.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
