---

title: "gnutls_record_send_range(3)"
name: "gnutls_record_send_range"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_send_range/"
description: "gnutls_record_send_range – API function"
---

<p>gnutls_record_send_range – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
ssize_t gnutls_record_send_range(gnutls_session_t session, const void * data, size_t data_size, const gnutls_range_st * range);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const void * data</dt> 
<dd>contains the data to send.</dd> 
<dt>size_t data_size</dt> 
<dd>is the length of the data.</dd> 
<dt>const gnutls_range_st * range</dt> 
<dd>is the range of lengths in which the real data length must be hidden.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function operates like <b>gnutls_record_send()</b> but, while <b>gnutls_record_send()</b> adds minimal padding to each TLS record, this function uses the TLS extra-padding feature to conceal the real data size within the range of lengths provided. Some TLS sessions do not support extra padding (e.g. stream ciphers in standard TLS or SSL3 sessions). To know whether the current session supports extra padding, and hence length hiding, use the <b>gnutls_record_can_use_length_hiding()</b> function.</p> <h2>NOTE</h2>
<p>This function currently is limited to blocking sockets.</p> <h2>RETURNS</h2>
<p>The number of bytes sent (that is data_size in a successful invocation), or a negative error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
