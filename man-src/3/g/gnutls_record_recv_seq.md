---

title: "gnutls_record_recv_seq(3)"
name: "gnutls_record_recv_seq"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_recv_seq/"
description: "gnutls_record_recv_seq – API function"
---

<p>gnutls_record_recv_seq – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
ssize_t gnutls_record_recv_seq(gnutls_session_t session, void * data, size_t data_size, unsigned char * seq);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>void * data</dt> 
<dd>the buffer that the data will be read into</dd> 
<dt>size_t data_size</dt> 
<dd>the number of requested bytes</dd> 
<dt>unsigned char * seq</dt> 
<dd>is the packet's 64-bit sequence number. Should have space for 8 bytes.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is the same as <b>gnutls_record_recv()</b>, except that it returns in addition to data, the sequence number of the data. This is useful in DTLS where record packets might be received out-of-order. The returned 8-byte sequence number is an integer in big-endian format and should be treated as a unique message identification.</p> <h2>RETURNS</h2>
<p>The number of bytes received and zero on EOF. A negative error code is returned in case of an error. The number of bytes received might be less than <i>data_size</i> .</p> <h2>SINCE</h2>
<p>3.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
