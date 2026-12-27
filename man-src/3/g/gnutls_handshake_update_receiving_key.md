---
title: "gnutls_handshake_update_receiving_key(3)"
name: "gnutls_handshake_update_receiving_key"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_handshake_update_receiving_key/"
description: "gnutls_handshake_update_receiving_key – API function"
---

<p>gnutls_handshake_update_receiving_key – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_handshake_update_receiving_key(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will update/refresh the session receiving keys when the TLS protocol is 1.3 or better. Unlike <b>gnutls_session_key_update()</b> this function does not notify the peer, it will only update the local keys.</p>
<p>If the negotiated version is not TLS 1.3 or better this function will return <b>GNUTLS_E_INVALID_REQUEST</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.8.11</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
