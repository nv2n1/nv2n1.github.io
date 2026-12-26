---

title: "gnutls_record_check_pending(3)"
name: "gnutls_record_check_pending"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_check_pending/"
description: "gnutls_record_check_pending – API function"
---

<p>gnutls_record_check_pending – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
size_t gnutls_record_check_pending(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function checks if there are unread data in the gnutls buffers. If the return value is non-zero the next call to <b>gnutls_record_recv()</b> is guaranteed not to block.</p> <h2>RETURNS</h2>
<p>Returns the size of the data or zero.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
