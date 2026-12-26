---

title: "gnutls_handshake_set_timeout(3)"
name: "gnutls_handshake_set_timeout"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_handshake_set_timeout/"
description: "gnutls_handshake_set_timeout – API function"
---

<p>gnutls_handshake_set_timeout – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_handshake_set_timeout(gnutls_session_t session, unsigned int ms);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned int ms</dt> 
<dd>is a timeout value in milliseconds</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the timeout for the TLS handshake process to the provided value. Use an <i>ms</i> value of zero to disable timeout, or <b>GNUTLS_DEFAULT_HANDSHAKE_TIMEOUT</b> for a reasonable default value. For the DTLS protocol, the more detailed <b>gnutls_dtls_set_timeouts()</b> is provided.</p>
<p>This function requires to set a pull timeout callback. See <b>gnutls_transport_set_pull_timeout_function()</b>.</p> <h2>SINCE</h2>
<p>3.1.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
