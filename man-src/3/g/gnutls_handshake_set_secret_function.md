---
title: "gnutls_handshake_set_secret_function(3)"
name: "gnutls_handshake_set_secret_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_handshake_set_secret_function/"
description: "gnutls_handshake_set_secret_function – API function"
---

<p>gnutls_handshake_set_secret_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_handshake_set_secret_function(gnutls_session_t session, gnutls_handshake_secret_func func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_handshake_secret_func func</dt> 
<dd>the secret func</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set a callback to be called when a new traffic secret is installed.</p> <h2>SINCE</h2>
<p>3.7.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
