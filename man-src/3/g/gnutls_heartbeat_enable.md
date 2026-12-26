---

title: "gnutls_heartbeat_enable(3)"
name: "gnutls_heartbeat_enable"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_heartbeat_enable/"
description: "gnutls_heartbeat_enable – API function"
---

<p>gnutls_heartbeat_enable – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_heartbeat_enable(gnutls_session_t session, unsigned int type);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned int type</dt> 
<dd>one of the GNUTLS_HB_* flags</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If this function is called with the <b>GNUTLS_HB_PEER_ALLOWED_TO_SEND</b> <br/> <i>type</i> , GnuTLS will allow heartbeat messages to be received. Moreover it also request the peer to accept heartbeat messages. This function must be called prior to TLS handshake.</p>
<p>If the <i>type</i> used is <b>GNUTLS_HB_LOCAL_ALLOWED_TO_SEND</b>, then the peer will be asked to accept heartbeat messages but not send ones.</p>
<p>The function <b>gnutls_heartbeat_allowed()</b> can be used to test Whether locally generated heartbeat messages can be accepted by the peer.</p> <h2>SINCE</h2>
<p>3.1.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
