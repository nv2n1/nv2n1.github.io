---
title: "gnutls_srp_server_get_username(3)"
name: "gnutls_srp_server_get_username"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_srp_server_get_username/"
description: "gnutls_srp_server_get_username – API function"
---

<p>gnutls_srp_server_get_username – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
const char * gnutls_srp_server_get_username(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the username of the peer. This should only be called in case of SRP authentication and in case of a server. Returns NULL in case of an error.</p> <h2>RETURNS</h2>
<p>SRP username of the peer, or NULL in case of error.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
