---
title: "gnutls_system_recv_timeout(3)"
name: "gnutls_system_recv_timeout"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_system_recv_timeout/"
description: "gnutls_system_recv_timeout – API function"
---

<p>gnutls_system_recv_timeout – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_system_recv_timeout(gnutls_transport_ptr_t ptr, unsigned int ms);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_transport_ptr_t ptr</dt> 
<dd>A file descriptor (wrapped in a gnutls_transport_ptr_t pointer)</dd> 
<dt>unsigned int ms</dt> 
<dd>The number of milliseconds to wait.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Wait for data to be received from the provided socket ( <i>ptr</i> ) within a timeout period in milliseconds, using <b>select()</b> on the provided <i>ptr</i> .</p>
<p>This function is provided as a helper for constructing custom callbacks for <b>gnutls_transport_set_pull_timeout_function()</b>, which can be used if you rely on socket file descriptors.</p>
<p>Returns -1 on error, 0 on timeout, positive value if data are available for reading.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
