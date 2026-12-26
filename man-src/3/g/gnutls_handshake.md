---

title: "gnutls_handshake(3)"
name: "gnutls_handshake"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_handshake/"
description: "gnutls_handshake – API function"
---

<p>gnutls_handshake – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_handshake(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function performs the handshake of the TLS/SSL protocol, and initializes the TLS session parameters.</p>
<p>The non-fatal errors expected by this function are: <b>GNUTLS_E_INTERRUPTED</b>, <b>GNUTLS_E_AGAIN</b>, <b>GNUTLS_E_WARNING_ALERT_RECEIVED</b>. When this function is called for re-handshake under TLS 1.2 or earlier, the non-fatal error code <b>GNUTLS_E_GOT_APPLICATION_DATA</b> may also be returned.</p>
<p>The former two interrupt the handshake procedure due to the transport layer being interrupted, and the latter because of a &quot;warning&quot; alert that was sent by the peer (it is always a good idea to check any received alerts). On these non-fatal errors call this function again, until it returns 0; cf. <b>gnutls_record_get_direction()</b> and <b>gnutls_error_is_fatal()</b>. In DTLS sessions the non-fatal error <b>GNUTLS_E_LARGE_PACKET</b> is also possible, and indicates that the MTU should be adjusted.</p>
<p>When this function is called by a server after a rehandshake request under TLS 1.2 or earlier the <b>GNUTLS_E_GOT_APPLICATION_DATA</b> error code indicates that some data were pending prior to peer initiating the handshake. Under TLS 1.3 this function when called after a successful handshake, is a no-op and always succeeds in server side; in client side this function is equivalent to <b>gnutls_session_key_update()</b> with <b>GNUTLS_KU_PEER</b> flag.</p>
<p>This function handles both full and abbreviated TLS handshakes (resumption). For abbreviated handshakes, in client side, the <b>gnutls_session_set_data()</b> should be called prior to this function to set parameters from a previous session. In server side, resumption is handled by either setting a DB back-end, or setting up keys for session tickets.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on a successful handshake, otherwise a negative error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
