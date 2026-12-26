---

title: "gnutls_heartbeat_ping(3)"
name: "gnutls_heartbeat_ping"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_heartbeat_ping/"
description: "gnutls_heartbeat_ping – API function"
---

<p>gnutls_heartbeat_ping – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_heartbeat_ping(gnutls_session_t session, size_t data_size, unsigned int max_tries, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>size_t data_size</dt> 
<dd>is the length of the ping payload.</dd> 
<dt>unsigned int max_tries</dt> 
<dd>if flags is <b>GNUTLS_HEARTBEAT_WAIT</b> then this sets the number of retransmissions. Use zero for indefinite (until timeout).</dd> 
<dt>unsigned int flags</dt> 
<dd>if <b>GNUTLS_HEARTBEAT_WAIT</b> then wait for pong or timeout instead of returning immediately.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sends a ping to the peer. If the <i>flags</i> is set to <b>GNUTLS_HEARTBEAT_WAIT</b> then it waits for a reply from the peer.</p>
<p>Note that it is highly recommended to use this function with the flag <b>GNUTLS_HEARTBEAT_WAIT</b>, or you need to handle retransmissions and timeouts manually.</p>
<p>The total TLS data transmitted as part of the ping message are given by the following formula: MAX(16, <i>data_size</i> )+<b>gnutls_record_overhead_size()</b>+3.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.1.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
