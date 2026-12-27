---
title: "gnutls_reauth(3)"
name: "gnutls_reauth"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_reauth/"
description: "gnutls_reauth – API function"
---

<p>gnutls_reauth – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_reauth(gnutls_session_t session, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned int flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function performs the post-handshake authentication for TLS 1.3. The post-handshake authentication is initiated by the server by calling this function. Clients respond when <b>GNUTLS_E_REAUTH_REQUEST</b> has been seen while receiving data.</p>
<p>The non-fatal errors expected by this function are: <b>GNUTLS_E_INTERRUPTED</b>, <b>GNUTLS_E_AGAIN</b>, as well as <b>GNUTLS_E_GOT_APPLICATION_DATA</b> when called on server side.</p>
<p>The former two interrupt the authentication procedure due to the transport layer being interrupted, and the latter because there were pending data prior to peer initiating the re-authentication. The server should read/process that data as unauthenticated and retry calling <b>gnutls_reauth()</b>.</p>
<p>When this function is called under TLS1.2 or earlier or the peer didn't advertise post-handshake auth, it always fails with <b>GNUTLS_E_INVALID_REQUEST</b>. The verification of the received peers certificate is delegated to the session or credentials verification callbacks. A server can check whether post handshake authentication is supported by the client by checking the session flags with <b>gnutls_session_get_flags()</b>.</p>
<p>Prior to calling this function in server side, the function <b>gnutls_certificate_server_set_request()</b> must be called setting expectations for the received certificate (request or require). If none are set this function will return with <b>GNUTLS_E_INVALID_REQUEST</b>.</p>
<p>Note that post handshake authentication is available irrespective of the initial negotiation type (PSK or certificate). In all cases however, certificate credentials must be set to the session prior to calling this function.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on a successful authentication, otherwise a negative error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
