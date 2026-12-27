---
title: "gnutls_record_send2(3)"
name: "gnutls_record_send2"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_send2/"
description: "gnutls_record_send2 – API function"
---

<p>gnutls_record_send2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
ssize_t gnutls_record_send2(gnutls_session_t session, const void * data, size_t data_size, size_t pad, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const void * data</dt> 
<dd>contains the data to send</dd> 
<dt>size_t data_size</dt> 
<dd>is the length of the data</dd> 
<dt>size_t pad</dt> 
<dd>padding to be added to the record</dd> 
<dt>unsigned flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function is identical to <b>gnutls_record_send()</b> except that it takes an extra argument to specify padding to be added the record. To determine the maximum size of padding, use <b>gnutls_record_get_max_size()</b> and <b>gnutls_record_overhead_size()</b>.</p>
<p>Note that in order for GnuTLS to provide constant time processing of padding and data in TLS1.3, the flag <b>GNUTLS_SAFE_PADDING_CHECK</b> must be used in <b>gnutls_init()</b>.</p> <h2>RETURNS</h2>
<p>The number of bytes sent, or a negative error code. The number of bytes sent might be less than <i>data_size</i> . The maximum number of bytes this function can send in a single call depends on the negotiated maximum record size.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
