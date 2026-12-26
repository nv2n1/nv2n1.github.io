---

title: "gnutls_transport_set_vec_push_function(3)"
name: "gnutls_transport_set_vec_push_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_transport_set_vec_push_function/"
description: "gnutls_transport_set_vec_push_function – API function"
---

<p>gnutls_transport_set_vec_push_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_transport_set_vec_push_function(gnutls_session_t session, gnutls_vec_push_func vec_func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_vec_push_func vec_func</dt> 
<dd>a callback function similar to <b>writev()</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>Using this function you can override the default <a href="/docs/linux/man/2-writev/">writev</a>(2) function for gnutls to send data. Setting this callback instead of <b>gnutls_transport_set_push_function()</b> is recommended since it introduces less overhead in the TLS handshake process.</p>
<p> <br/> <i>vec_func</i> is of the form, ssize_t (*gnutls_vec_push_func) (gnutls_transport_ptr_t, const giovec_t * iov, int iovcnt);</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
