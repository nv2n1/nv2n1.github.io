---
title: "gnutls_record_recv_early_data(3)"
name: "gnutls_record_recv_early_data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_recv_early_data/"
description: "gnutls_record_recv_early_data – API function"
---

<p>gnutls_record_recv_early_data – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
ssize_t gnutls_record_recv_early_data(gnutls_session_t session, void * data, size_t data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>void * data</dt> 
<dd>the buffer that the data will be read into</dd> 
<dt>size_t data_size</dt> 
<dd>the number of requested bytes</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function can be used by a server to retrieve data sent early in the handshake processes when resuming a session. This is used to implement a zero-roundtrip (0-RTT) mode. It has the same semantics as <b>gnutls_record_recv()</b>.</p>
<p>This function can be called either in a handshake hook, or after the handshake is complete.</p> <h2>RETURNS</h2>
<p>The number of bytes received and zero when early data reading is complete. A negative error code is returned in case of an error. If no early data is received during the handshake, this function returns <b>GNUTLS_E_REQUESTED_DATA_NOT_AVAILABLE</b>. The number of bytes received might be less than the requested <br/> <i>data_size</i> .</p> <h2>SINCE</h2>
<p>3.6.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
