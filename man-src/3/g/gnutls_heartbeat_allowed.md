---

title: "gnutls_heartbeat_allowed(3)"
name: "gnutls_heartbeat_allowed"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_heartbeat_allowed/"
description: "gnutls_heartbeat_allowed – API function"
---

<p>gnutls_heartbeat_allowed – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned gnutls_heartbeat_allowed(gnutls_session_t session, unsigned int type);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned int type</dt> 
<dd>one of <b>GNUTLS_HB_LOCAL_ALLOWED_TO_SEND</b> and <b>GNUTLS_HB_PEER_ALLOWED_TO_SEND</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will check whether heartbeats are allowed to be sent or received in this session.</p> <h2>RETURNS</h2>
<p>Non zero if heartbeats are allowed.</p> <h2>SINCE</h2>
<p>3.1.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
