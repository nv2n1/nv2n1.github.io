---

title: "gnutls_session_get_data2(3)"
name: "gnutls_session_get_data2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_get_data2/"
description: "gnutls_session_get_data2 – API function"
---

<p>gnutls_session_get_data2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_session_get_data2(gnutls_session_t session, gnutls_datum_t * data);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_datum_t * data</dt> 
<dd>is a pointer to a datum that will hold the session.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns necessary parameters to support resumption. The client should call this function and store the returned session data. A session can be resumed later by calling <b>gnutls_session_set_data()</b> with the returned data. Note that under TLS 1.3, it is recommended for clients to use session parameters only once, to prevent passive-observers from correlating the different connections.</p>
<p>The returned <i>data</i> are allocated and must be released using <b>gnutls_free()</b>.</p>
<p>This function will fail if called prior to handshake completion. In case of false start TLS, the handshake completes only after data have been successfully received from the peer.</p>
<p>Under TLS1.3 session resumption is possible only after a session ticket is received by the client. To ensure that such a ticket has been received use <b>gnutls_session_get_flags()</b> and check for flag <b>GNUTLS_SFLAGS_SESSION_TICKET</b>; if this flag is not set, this function will wait for a new ticket within an estimated roundtrip, and if not received will return dummy data which cannot lead to resumption.</p>
<p>To get notified when new tickets are received by the server use <b>gnutls_handshake_set_hook_function()</b> to wait for <b>GNUTLS_HANDSHAKE_NEW_SESSION_TICKET</b> messages. Each call of <b>gnutls_session_get_data2()</b> after a ticket is received, will return session resumption data corresponding to the last received ticket.</p>
<p>Note that this function under TLS1.3 requires a callback to be set with <b>gnutls_transport_set_pull_timeout_function()</b> for successful operation. There was a bug before 3.6.10 which could make this function fail if that callback was not set. On later versions if not set, the function will return a successful error code, but will return dummy data that cannot lead to a resumption.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise an error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
