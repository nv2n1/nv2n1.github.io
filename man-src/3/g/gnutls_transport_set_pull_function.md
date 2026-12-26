---

title: "gnutls_transport_set_pull_function(3)"
name: "gnutls_transport_set_pull_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_transport_set_pull_function/"
description: "gnutls_transport_set_pull_function – API function"
---

<p>gnutls_transport_set_pull_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_transport_set_pull_function(gnutls_session_t session, gnutls_pull_func pull_func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_pull_func pull_func</dt> 
<dd>a callback function similar to <b>read()</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is the function where you set a function for gnutls to receive data. Normally, if you use berkeley style sockets, do not need to use this function since the default <a href="/docs/linux/man/2-recv/">recv</a>(2) will probably be ok. The callback should return 0 on connection termination, a positive number indicating the number of bytes received, and -1 on error.</p>
<p> <br/> <i>gnutls_pull_func</i> is of the form, ssize_t (*gnutls_pull_func)(gnutls_transport_ptr_t, void*, size_t);</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
