---

title: "gnutls_dtls_prestate_set(3)"
name: "gnutls_dtls_prestate_set"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_dtls_prestate_set/"
description: "gnutls_dtls_prestate_set – API function"
---

<p>gnutls_dtls_prestate_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dtls.h&gt;
void gnutls_dtls_prestate_set(gnutls_session_t session, gnutls_dtls_prestate_st * prestate);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>a new session</dd> 
<dt>gnutls_dtls_prestate_st * prestate</dt> 
<dd>contains the client's prestate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will associate the prestate acquired by the cookie authentication with the client, with the newly established session.</p>
<p>This functions must be called after a successful <b>gnutls_dtls_cookie_verify()</b> and should be succeeded by the actual DTLS handshake using <b>gnutls_handshake()</b>.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
