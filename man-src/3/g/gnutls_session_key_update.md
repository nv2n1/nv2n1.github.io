---
title: "gnutls_session_key_update(3)"
name: "gnutls_session_key_update"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_key_update/"
description: "gnutls_session_key_update – API function"
---

<p>gnutls_session_key_update – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_key_update(gnutls_session_t session, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned flags</dt> 
<dd>zero of <b>GNUTLS_KU_PEER</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will update/refresh the session keys when the TLS protocol is 1.3 or better. The peer is notified of the update by sending a message, so this function should be treated similarly to <b>gnutls_record_send()</b> --i.e., it may return <b>GNUTLS_E_AGAIN</b> or <b>GNUTLS_E_INTERRUPTED</b>.</p>
<p>When this flag <b>GNUTLS_KU_PEER</b> is specified, this function in addition to updating the local keys, will ask the peer to refresh its keys too.</p>
<p>If the negotiated version is not TLS 1.3 or better this function will return <b>GNUTLS_E_INVALID_REQUEST</b>.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
