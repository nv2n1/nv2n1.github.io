---

title: "gnutls_session_get_random(3)"
name: "gnutls_session_get_random"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_get_random/"
description: "gnutls_session_get_random – API function"
---

<p>gnutls_session_get_random – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_session_get_random(gnutls_session_t session, gnutls_datum_t * client, gnutls_datum_t * server);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_datum_t * client</dt> 
<dd>the client part of the random</dd> 
<dt>gnutls_datum_t * server</dt> 
<dd>the server part of the random</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns pointers to the client and server random fields used in the TLS handshake. The pointers are not to be modified or deallocated.</p>
<p>If a client random value has not yet been established, the output will be garbage.</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
