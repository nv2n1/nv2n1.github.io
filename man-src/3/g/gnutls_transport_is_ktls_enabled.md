---
title: "gnutls_transport_is_ktls_enabled(3)"
name: "gnutls_transport_is_ktls_enabled"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_transport_is_ktls_enabled/"
description: "gnutls_transport_is_ktls_enabled – API function"
---

<p>gnutls_transport_is_ktls_enabled – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
gnutls_transport_ktls_enable_flags_t gnutls_transport_is_ktls_enabled(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Checks if KTLS is now enabled and was properly inicialized.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_KTLS_RECV</b>, <b>GNUTLS_KTLS_SEND</b>, <b>GNUTLS_KTLS_DUPLEX</b>, otherwise 0</p> <h2>SINCE</h2>
<p>3.7.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
