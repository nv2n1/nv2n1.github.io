---

title: "gnutls_record_get_direction(3)"
name: "gnutls_record_get_direction"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_get_direction/"
description: "gnutls_record_get_direction – API function"
---

<p>gnutls_record_get_direction – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_record_get_direction(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is useful to determine whether a GnuTLS function was interrupted while sending or receiving, so that <b>select()</b> or <b>poll()</b> may be called appropriately.</p>
<p>It provides information about the internals of the record protocol and is only useful if a prior gnutls function call, e.g. <b>gnutls_handshake()</b>, was interrupted and returned <b>GNUTLS_E_INTERRUPTED</b> or <b>GNUTLS_E_AGAIN</b>. After such an interrupt applications may call <b>select()</b> or <b>poll()</b> before restoring the interrupted GnuTLS function.</p>
<p>This function's output is unreliable if you are using the same <br/> <i>session</i> in different threads for sending and receiving.</p> <h2>RETURNS</h2>
<p>0 if interrupted while trying to read data, or 1 while trying to write data.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
