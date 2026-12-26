---

title: "gnutls_heartbeat_get_timeout(3)"
name: "gnutls_heartbeat_get_timeout"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_heartbeat_get_timeout/"
description: "gnutls_heartbeat_get_timeout – API function"
---

<p>gnutls_heartbeat_get_timeout – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
unsigned int gnutls_heartbeat_get_timeout(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the milliseconds remaining for a retransmission of the previously sent ping message. This function is useful when ping is used in non-blocking mode, to estimate when to call <b>gnutls_heartbeat_ping()</b> if no packets have been received.</p> <h2>RETURNS</h2>
<p>the remaining time in milliseconds.</p> <h2>SINCE</h2>
<p>3.1.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
