---
title: "gnutls_handshake_write(3)"
name: "gnutls_handshake_write"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_handshake_write/"
description: "gnutls_handshake_write – API function"
---

<p>gnutls_handshake_write – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_handshake_write(gnutls_session_t session, gnutls_record_encryption_level_t level, const void * data, size_t data_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_record_encryption_level_t level</dt> 
<dd>the current encryption level for reading a handshake message</dd> 
<dt>const void * data</dt> 
<dd>the (const) handshake data to be processed</dd> 
<dt>size_t data_size</dt> 
<dd>the size of data</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function processes a handshake message in the encryption level specified with <i>level</i> . Prior to calling this function, a handshake read callback must be set on <i>session</i> . Use <b>gnutls_handshake_set_read_function()</b> to do this.</p> <h2>SINCE</h2>
<p>3.7.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
