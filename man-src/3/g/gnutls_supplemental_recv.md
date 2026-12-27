---
title: "gnutls_supplemental_recv(3)"
name: "gnutls_supplemental_recv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_supplemental_recv/"
description: "gnutls_supplemental_recv – API function"
---

<p>gnutls_supplemental_recv – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_supplemental_recv(gnutls_session_t session, unsigned do_recv_supplemental);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned do_recv_supplemental</dt> 
<dd>non-zero in order to expect supplemental data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is to be called by an extension handler to instruct gnutls to attempt to receive supplemental data during the handshake process.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
