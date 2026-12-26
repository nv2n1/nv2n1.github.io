---

title: "gnutls_handshake_set_random(3)"
name: "gnutls_handshake_set_random"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_handshake_set_random/"
description: "gnutls_handshake_set_random – API function"
---

<p>gnutls_handshake_set_random – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_handshake_set_random(gnutls_session_t session, const gnutls_datum_t * random);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const gnutls_datum_t * random</dt> 
<dd>a random value of 32-bytes</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will explicitly set the server or client hello random value in the subsequent TLS handshake. The random value should be a 32-byte value.</p>
<p>Note that this function should not normally be used as gnutls will select automatically a random value for the handshake.</p>
<p>This function should not be used when resuming a session.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p>
<p>Since 3.1.9</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
