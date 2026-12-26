---

title: "gnutls_transport_set_push_function(3)"
name: "gnutls_transport_set_push_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_transport_set_push_function/"
description: "gnutls_transport_set_push_function – API function"
---

<p>gnutls_transport_set_push_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_transport_set_push_function(gnutls_session_t session, gnutls_push_func push_func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_push_func push_func</dt> 
<dd>a callback function similar to <b>write()</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is the function where you set a push function for gnutls to use in order to send data. If you are going to use berkeley style sockets, you do not need to use this function since the default <a href="/docs/linux/man/2-send/">send</a>(2) will probably be ok. Otherwise you should specify this function for gnutls to be able to send data. The callback should return a positive number indicating the bytes sent, and -1 on error.</p>
<p> <br/> <i>push_func</i> is of the form, ssize_t (*gnutls_push_func)(gnutls_transport_ptr_t, const void*, size_t);</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
