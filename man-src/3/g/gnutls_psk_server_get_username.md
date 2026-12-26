---

title: "gnutls_psk_server_get_username(3)"
name: "gnutls_psk_server_get_username"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_psk_server_get_username/"
description: "gnutls_psk_server_get_username – API function"
---

<p>gnutls_psk_server_get_username – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const char * gnutls_psk_server_get_username(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This should only be called in case of PSK authentication and in case of a server.</p>
<p>The returned pointer should be considered constant (do not free) and valid for the lifetime of the session.</p>
<p>This function will return <b>NULL</b> if the username has embedded NULL bytes. In that case, <b>gnutls_psk_server_get_username2()</b> should be used to retrieve the username.</p> <h2>RETURNS</h2>
<p>the username of the peer, or <b>NULL</b> in case of an error, or if the username has embedded NULLs.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
