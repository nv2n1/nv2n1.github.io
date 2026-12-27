---
title: "gnutls_oid_to_gost_paramset(3)"
name: "gnutls_oid_to_gost_paramset"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_oid_to_gost_paramset/"
description: "gnutls_oid_to_gost_paramset – API function"
---

<p>gnutls_oid_to_gost_paramset – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_gost_paramset_t gnutls_oid_to_gost_paramset(const char * oid);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * oid</dt> 
<dd>is an object identifier</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a textual object identifier to a <b>gnutls_gost_paramset_t</b> value.</p> <h2>RETURNS</h2>
<p>a <b>gnutls_gost_paramset_get_oid</b> of the specified GOST 28147 param st, or <b>GNUTLS_GOST_PARAMSET_UNKNOWN</b> on failure.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
