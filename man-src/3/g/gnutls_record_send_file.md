---
title: "gnutls_record_send_file(3)"
name: "gnutls_record_send_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_send_file/"
description: "gnutls_record_send_file – API function"
---

<p>gnutls_record_send_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
ssize_t gnutls_record_send_file(gnutls_session_t session, int fd, off_t * offset, size_t count);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>int fd</dt> 
<dd>file descriptor from which to read data.</dd> 
<dt>off_t * offset</dt> 
<dd>Is relative to file offset, denotes the starting location for reading. after function returns, it point to position following last read byte.</dd> 
<dt>size_t count</dt> 
<dd>is the length of the data in bytes to be read from file and send.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sends data from <i>fd</i> . If KTLS (kernel TLS) is enabled, it will use the <b>sendfile()</b> system call to avoid overhead of copying data between user space and the kernel. Otherwise, this functionality is merely emulated by calling <b>read()</b> and <b>gnutls_record_send()</b>. If this implementation is suboptimal, check whether KTLS is enabled using <b>gnutls_transport_is_ktls_enabled()</b>.</p>
<p>If <i>offset</i> is NULL then file offset is incremented by number of bytes send, otherwise file offset remains unchanged.</p> <h2>RETURNS</h2>
<p>The number of bytes sent, or a negative error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
