---
title: "gnutls_digest_get_oid(3)"
name: "gnutls_digest_get_oid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_digest_get_oid/"
description: "gnutls_digest_get_oid – API function"
---

<p>gnutls_digest_get_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const char * gnutls_digest_get_oid(gnutls_digest_algorithm_t algorithm);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_digest_algorithm_t algorithm</dt> 
<dd>is a digest algorithm</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a <b>gnutls_digest_algorithm_t</b> value to its object identifier.</p> <h2>RETURNS</h2>
<p>a string that contains the object identifier of the specified digest algorithm, or <b>NULL</b>.</p> <h2>SINCE</h2>
<p>3.4.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
