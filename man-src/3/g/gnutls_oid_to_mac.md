---
title: "gnutls_oid_to_mac(3)"
name: "gnutls_oid_to_mac"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_oid_to_mac/"
description: "gnutls_oid_to_mac – API function"
---

<p>gnutls_oid_to_mac – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_mac_algorithm_t gnutls_oid_to_mac(const char * oid);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * oid</dt> 
<dd>is an object identifier</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a textual object identifier typically from PKCS<b>5</b> values to a <b>gnutls_mac_algorithm_t</b> value.</p> <h2>RETURNS</h2>
<p>a <b>gnutls_mac_algorithm_t</b> id of the specified digest algorithm, or <b>GNUTLS_MAC_UNKNOWN</b> on failure.</p> <h2>SINCE</h2>
<p>3.5.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
