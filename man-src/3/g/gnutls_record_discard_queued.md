---
title: "gnutls_record_discard_queued(3)"
name: "gnutls_record_discard_queued"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_discard_queued/"
description: "gnutls_record_discard_queued – API function"
---

<p>gnutls_record_discard_queued – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
size_t gnutls_record_discard_queued(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function discards all queued to be sent packets in a DTLS session. These are the packets queued after an interrupted <b>gnutls_record_send()</b>.</p>
<p>This function can only be used with transports where <b>send()</b> is an all-or-nothing operation (e.g., UDP). When partial writes are allowed this function will cause session errors.</p> <h2>RETURNS</h2>
<p>The number of bytes discarded.</p> <h2>SINCE</h2>
<p>3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
