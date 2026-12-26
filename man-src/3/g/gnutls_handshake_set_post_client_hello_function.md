---

title: "gnutls_handshake_set_post_client_hello_function(3)"
name: "gnutls_handshake_set_post_client_hello_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_handshake_set_post_client_hello_function/"
description: "gnutls_handshake_set_post_client_hello_function – API function"
---

<p>gnutls_handshake_set_post_client_hello_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_handshake_set_post_client_hello_function(gnutls_session_t session, gnutls_handshake_simple_hook_func func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_handshake_simple_hook_func func</dt> 
<dd>is the function to be called</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set a callback to be called after the client hello has been received (callback valid in server side only). This allows the server to adjust settings based on received extensions.</p>
<p>Those settings could be ciphersuites, requesting certificate, or anything else except for version negotiation (this is done before the hello message is parsed).</p>
<p>This callback must return 0 on success or a gnutls error code to terminate the handshake.</p>
<p>Since GnuTLS 3.3.5 the callback is allowed to return <b>GNUTLS_E_AGAIN</b> or <b>GNUTLS_E_INTERRUPTED</b> to put the handshake on hold. In that case <b>gnutls_handshake()</b> will return <b>GNUTLS_E_INTERRUPTED</b> and can be resumed when needed.</p> <h2>WARNING</h2>
<p>You should not use this function to terminate the handshake based on client input unless you know what you are doing. Before the handshake is finished there is no way to know if there is a man-in-the-middle attack being performed.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
