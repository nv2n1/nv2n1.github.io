---

title: "gnutls_transport_set_pull_timeout_function(3)"
name: "gnutls_transport_set_pull_timeout_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_transport_set_pull_timeout_function/"
description: "gnutls_transport_set_pull_timeout_function – API function"
---

<p>gnutls_transport_set_pull_timeout_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_transport_set_pull_timeout_function(gnutls_session_t session, gnutls_pull_timeout_func func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_pull_timeout_func func</dt> 
<dd>a callback function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is the function where you set a function for gnutls to know whether data are ready to be received. It should wait for data a given time frame in milliseconds. The callback should return 0 on timeout, a positive number if data can be received, and -1 on error. You'll need to override this function if <b>select()</b> is not suitable for the provided transport calls.</p>
<p>As with <b>select()</b>, if the timeout value is zero the callback should return zero if no data are immediately available. The special value <b>GNUTLS_INDEFINITE_TIMEOUT</b> indicates that the callback should wait indefinitely for data.</p>
<p> <br/> <i>gnutls_pull_timeout_func</i> is of the form, int (*gnutls_pull_timeout_func)(gnutls_transport_ptr_t, unsigned int ms);</p>
<p>This callback is necessary when <b>gnutls_handshake_set_timeout()</b> or <b>gnutls_record_set_timeout()</b> are set, under TLS1.3 and for enforcing the DTLS mode timeouts when in blocking mode.</p>
<p>For compatibility with future GnuTLS versions this callback must be set when a custom pull function is registered. The callback will not be used when the session is in TLS mode with non-blocking sockets. That is, when <b>GNUTLS_NONBLOCK</b> is specified for a TLS session in <b>gnutls_init()</b>.</p>
<p>The helper function <b>gnutls_system_recv_timeout()</b> is provided to simplify writing callbacks.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
