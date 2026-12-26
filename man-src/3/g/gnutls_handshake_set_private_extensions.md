---

title: "gnutls_handshake_set_private_extensions(3)"
name: "gnutls_handshake_set_private_extensions"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_handshake_set_private_extensions/"
description: "gnutls_handshake_set_private_extensions – API function"
---

<p>gnutls_handshake_set_private_extensions – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_handshake_set_private_extensions(gnutls_session_t session, int allow);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>int allow</dt> 
<dd>is an integer (0 or 1)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will enable or disable the use of private cipher suites (the ones that start with 0xFF). By default or if <i>allow</i> is 0 then these cipher suites will not be advertised nor used.</p>
<p>Currently GnuTLS does not include such cipher-suites or compression algorithms.</p>
<p>Enabling the private ciphersuites when talking to other than gnutls servers and clients may cause interoperability problems.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
