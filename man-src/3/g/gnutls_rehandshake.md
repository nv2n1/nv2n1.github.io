---

title: "gnutls_rehandshake(3)"
name: "gnutls_rehandshake"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_rehandshake/"
description: "gnutls_rehandshake – API function"
---

<p>gnutls_rehandshake – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_rehandshake(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function can only be called in server side, and instructs a TLS 1.2 or earlier client to renegotiate parameters (perform a handshake), by sending a hello request message.</p>
<p>If this function succeeds, the calling application should call <b>gnutls_record_recv()</b> until <b>GNUTLS_E_REHANDSHAKE</b> is returned to clear any pending data. If the <b>GNUTLS_E_REHANDSHAKE</b> error code is not seen, then the handshake request was not followed by the peer (the TLS protocol does not require the client to do, and such compliance should be handled by the application protocol).</p>
<p>Once the <b>GNUTLS_E_REHANDSHAKE</b> error code is seen, the calling application should proceed to calling <b>gnutls_handshake()</b> to negotiate the new parameters.</p>
<p>If the client does not wish to renegotiate parameters he may reply with an alert message, and in that case the return code seen by subsequent <b>gnutls_record_recv()</b> will be <b>GNUTLS_E_WARNING_ALERT_RECEIVED</b> with the specific alert being <b>GNUTLS_A_NO_RENEGOTIATION</b>. A client may also choose to ignore this request.</p>
<p>Under TLS 1.3 this function is equivalent to <b>gnutls_session_key_update()</b> with the <b>GNUTLS_KU_PEER</b> flag. In that case subsequent calls to <b>gnutls_record_recv()</b> will not return <b>GNUTLS_E_REHANDSHAKE</b>, and calls to <b>gnutls_handshake()</b> in server side are a no-op.</p>
<p>This function always fails with <b>GNUTLS_E_INVALID_REQUEST</b> when called in client side.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, otherwise a negative error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
