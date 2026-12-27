---
title: "gnutls_psk_server_get_username2(3)"
name: "gnutls_psk_server_get_username2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_psk_server_get_username2/"
description: "gnutls_psk_server_get_username2 – API function"
---

<p>gnutls_psk_server_get_username2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_psk_server_get_username2(gnutls_session_t session, gnutls_datum_t * username);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd> 
<dt>gnutls_datum_t * username</dt> 
<dd>a datum that will be filled in by this function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Return a pointer to the username of the peer in the supplied datum. Does not need to be null-terminated.</p>
<p>This should only be called in case of PSK authentication and in case of a server.</p>
<p>The returned pointer should be considered constant (do not free) and valid for the lifetime of the session.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b>, or a negative value in case of an error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
