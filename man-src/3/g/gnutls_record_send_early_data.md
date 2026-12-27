---
title: "gnutls_record_send_early_data(3)"
name: "gnutls_record_send_early_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_send_early_data/"
description: "gnutls_record_send_early_data – API function"
---

<p>gnutls_record_send_early_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
ssize_t gnutls_record_send_early_data(gnutls_session_t session, const void * data, size_t data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const void * data</dt> 
<dd>contains the data to send</dd> 
<dt>size_t data_size</dt> 
<dd>is the length of the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function can be used by a client to send data early in the handshake processes when resuming a session. This is used to implement a zero-roundtrip (0-RTT) mode. It has the same semantics as <b>gnutls_record_send()</b>.</p>
<p>There may be a limit to the amount of data sent as early data. Use <b>gnutls_record_get_max_early_data_size()</b> to check the limit. If the limit exceeds, this function returns <b>GNUTLS_E_RECORD_LIMIT_REACHED</b>.</p> <h2>RETURNS</h2>
<p>The number of bytes sent, or a negative error code. The number of bytes sent might be less than <i>data_size</i> . The maximum number of bytes this function can send in a single call depends on the negotiated maximum record size.</p> <h2>SINCE</h2>
<p>3.6.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
