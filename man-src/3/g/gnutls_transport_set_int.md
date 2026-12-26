---

title: "gnutls_transport_set_int(3)"
name: "gnutls_transport_set_int"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_transport_set_int/"
description: "gnutls_transport_set_int – API function"
---

<p>gnutls_transport_set_int – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_transport_set_int(gnutls_session_t session, int fd);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>int fd</dt> 
<dd>is the socket descriptor for the connection.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the first argument of the transport function, such as <b>send()</b> and <b>recv()</b> for the default callbacks using the system's socket API.</p>
<p>This function is equivalent to calling <b>gnutls_transport_set_ptr()</b> with the descriptor, but requires no casts.</p> <h2>SINCE</h2>
<p>3.1.9</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
