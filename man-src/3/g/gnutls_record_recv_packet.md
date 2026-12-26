---

title: "gnutls_record_recv_packet(3)"
name: "gnutls_record_recv_packet"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_recv_packet/"
description: "gnutls_record_recv_packet – API function"
---

<p>gnutls_record_recv_packet – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
ssize_t gnutls_record_recv_packet(gnutls_session_t session, gnutls_packet_t * packet);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_packet_t * packet</dt> 
<dd>the structure that will hold the packet data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This is a lower-level function than <b>gnutls_record_recv()</b> and allows to directly receive the whole decrypted packet. That avoids a memory copy, and is intended to be used by applications seeking high performance.</p>
<p>The received packet is accessed using <b>gnutls_packet_get()</b> and must be deinitialized using <b>gnutls_packet_deinit()</b>. The returned packet will be <b>NULL</b> if the return value is zero (EOF).</p> <h2>RETURNS</h2>
<p>The number of bytes received and zero on EOF (for stream connections). A negative error code is returned in case of an error.</p> <h2>SINCE</h2>
<p>3.3.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
