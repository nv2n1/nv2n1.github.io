---

title: "gnutls_record_send(3)"
name: "gnutls_record_send"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_send/"
description: "gnutls_record_send – API function"
---

<p>gnutls_record_send – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
ssize_t gnutls_record_send(gnutls_session_t session, const void * data, size_t data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const void * data</dt> 
<dd>contains the data to send</dd> 
<dt>size_t data_size</dt> 
<dd>is the length of the data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function has the similar semantics with <b>send()</b>. The only difference is that it accepts a GnuTLS session, and uses different error codes. Note that if the send buffer is full, <b>send()</b> will block this function. See the <b>send()</b> documentation for more information.</p>
<p>You can replace the default push function which is <b>send()</b>, by using <b>gnutls_transport_set_push_function()</b>.</p>
<p>If the EINTR is returned by the internal push function then <b>GNUTLS_E_INTERRUPTED</b> will be returned. If <b>GNUTLS_E_INTERRUPTED</b> or <b>GNUTLS_E_AGAIN</b> is returned, you must call this function again with the exact same parameters, or provide a <b>NULL</b> pointer for <i>data</i> and 0 for <i>data_size</i> , in order to write the same data as before. If you wish to discard the previous data instead of retrying, you must call <b>gnutls_record_discard_queued()</b> before calling this function with different parameters. Note that the latter works only on special transports (e.g., UDP). cf. <b>gnutls_record_get_direction()</b>.</p>
<p>Note that in DTLS this function will return the <b>GNUTLS_E_LARGE_PACKET</b> error code if the send data exceed the data MTU value - as returned by <b>gnutls_dtls_get_data_mtu()</b>. The errno value EMSGSIZE also maps to <b>GNUTLS_E_LARGE_PACKET</b>. Note that since 3.2.13 this function can be called under cork in DTLS mode, and will refuse to send data over the MTU size by returning <b>GNUTLS_E_LARGE_PACKET</b>.</p> <h2>RETURNS</h2>
<p>The number of bytes sent, or a negative error code. The number of bytes sent might be less than <i>data_size</i> . The maximum number of bytes this function can send in a single call depends on the negotiated maximum record size.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
