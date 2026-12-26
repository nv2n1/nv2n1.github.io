---

title: "gnutls_record_recv(3)"
name: "gnutls_record_recv"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_recv/"
description: "gnutls_record_recv – API function"
---

<p>gnutls_record_recv – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
ssize_t gnutls_record_recv(gnutls_session_t session, void * data, size_t data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>void * data</dt> 
<dd>the buffer that the data will be read into</dd> 
<dt>size_t data_size</dt> 
<dd>the number of requested bytes</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function has the similar semantics with <b>recv()</b>. The only difference is that it accepts a GnuTLS session, and uses different error codes. In the special case that the peer requests a renegotiation, the caller will receive an error code of <b>GNUTLS_E_REHANDSHAKE</b>. In case of a client, this message may be simply ignored, replied with an alert <b>GNUTLS_A_NO_RENEGOTIATION</b>, or replied with a new handshake, depending on the client's will. A server receiving this error code can only initiate a new handshake or terminate the session.</p>
<p>If <b>EINTR</b> is returned by the internal pull function (the default is <b>recv()</b>) then <b>GNUTLS_E_INTERRUPTED</b> will be returned. If <b>GNUTLS_E_INTERRUPTED</b> or <b>GNUTLS_E_AGAIN</b> is returned, you must call this function again to get the data. See also <b>gnutls_record_get_direction()</b>.</p> <h2>RETURNS</h2>
<p>The number of bytes received and zero on EOF (for stream connections). A negative error code is returned in case of an error. The number of bytes received might be less than the requested <i>data_size</i> .</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
