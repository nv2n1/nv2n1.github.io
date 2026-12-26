---

title: "gnutls_record_set_max_size(3)"
name: "gnutls_record_set_max_size"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_set_max_size/"
description: "gnutls_record_set_max_size – API function"
---

<p>gnutls_record_set_max_size – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
ssize_t gnutls_record_set_max_size(gnutls_session_t session, size_t size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>size_t size</dt> 
<dd>is the new size</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the maximum amount of plaintext sent and received in a record in this connection.</p>
<p>Prior to 3.6.4, this function was implemented using a TLS extension called 'max fragment length', which limits the acceptable values to 512(=2^9), 1024(=2^10), 2048(=2^11) and 4096(=2^12).</p>
<p>Since 3.6.4, the limit is also negotiated through a new TLS extension called 'record size limit', which doesn't have the limitation, as long as the value ranges between 512 and 16384. Note that while the 'record size limit' extension is preferred, not all TLS implementations use or even understand the extension.</p> <h2>DEPRECATED</h2>
<p>if the client can assume that the 'record size limit' extension is supported by the server, we recommend using <b>gnutls_record_set_max_recv_size()</b> instead.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
