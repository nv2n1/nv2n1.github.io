---

title: "gnutls_psk_client_get_hint(3)"
name: "gnutls_psk_client_get_hint"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_psk_client_get_hint/"
description: "gnutls_psk_client_get_hint – API function"
---

<p>gnutls_psk_client_get_hint – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const char * gnutls_psk_client_get_hint(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The PSK identity hint may give the client help in deciding which username to use. This should only be called in case of PSK authentication and in case of a client.</p> <h2>NOTE</h2>
<p>there is no hint in TLS 1.3, so this function will return <b>NULL</b> if TLS 1.3 has been negotiated.</p> <h2>RETURNS</h2>
<p>the identity hint of the peer, or <b>NULL</b> in case of an error or if TLS 1.3 is being used.</p> <h2>SINCE</h2>
<p>2.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
