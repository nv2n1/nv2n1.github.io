---

title: "gnutls_transport_get_int2(3)"
name: "gnutls_transport_get_int2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_transport_get_int2/"
description: "gnutls_transport_get_int2 – API function"
---

<p>gnutls_transport_get_int2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_transport_get_int2(gnutls_session_t session, int * recv_int, int * send_int);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>int * recv_int</dt> 
<dd>will hold the value for the pull function</dd> 
<dt>int * send_int</dt> 
<dd>will hold the value for the push function</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Used to get the arguments of the transport functions (like PUSH and PULL). These should have been set using <b>gnutls_transport_set_int2()</b>.</p> <h2>SINCE</h2>
<p>3.1.9</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
