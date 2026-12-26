---

title: "gnutls_transport_set_errno_function(3)"
name: "gnutls_transport_set_errno_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_transport_set_errno_function/"
description: "gnutls_transport_set_errno_function – API function"
---

<p>gnutls_transport_set_errno_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_transport_set_errno_function(gnutls_session_t session, gnutls_errno_func errno_func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_errno_func errno_func</dt> 
<dd>a callback function similar to <b>write()</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is the function where you set a function to retrieve errno after a failed push or pull operation.</p>
<p> <br/> <i>errno_func</i> is of the form, int (*gnutls_errno_func)(gnutls_transport_ptr_t); and should return the errno.</p> <h2>SINCE</h2>
<p>2.12.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
