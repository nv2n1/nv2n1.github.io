---
title: "gnutls_session_ticket_send(3)"
name: "gnutls_session_ticket_send"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_ticket_send/"
description: "gnutls_session_ticket_send – API function"
---

<p>gnutls_session_ticket_send – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_ticket_send(gnutls_session_t session, unsigned nr, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned nr</dt> 
<dd>the number of tickets to send</dd> 
<dt>unsigned flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sends a fresh session ticket to the peer. This is relevant only in server side under TLS1.3. This function may also return <b>GNUTLS_E_AGAIN</b> or <b>GNUTLS_E_INTERRUPTED</b> and in that case it must be called again.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or a negative error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
