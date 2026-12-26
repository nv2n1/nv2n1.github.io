---

title: "gnutls_heartbeat_set_timeouts(3)"
name: "gnutls_heartbeat_set_timeouts"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_heartbeat_set_timeouts/"
description: "gnutls_heartbeat_set_timeouts – API function"
---

<p>gnutls_heartbeat_set_timeouts – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_heartbeat_set_timeouts(gnutls_session_t session, unsigned int retrans_timeout, unsigned int total_timeout);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned int retrans_timeout</dt> 
<dd>The time at which a retransmission will occur in milliseconds</dd> 
<dt>unsigned int total_timeout</dt> 
<dd>The time at which the connection will be aborted, in milliseconds.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will override the timeouts for the DTLS heartbeat protocol. The retransmission timeout is the time after which a message from the peer is not received, the previous request will be retransmitted. The total timeout is the time after which the handshake will be aborted with <b>GNUTLS_E_TIMEDOUT</b>.</p> <h2>SINCE</h2>
<p>3.1.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
