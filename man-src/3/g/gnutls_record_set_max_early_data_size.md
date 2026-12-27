---
title: "gnutls_record_set_max_early_data_size(3)"
name: "gnutls_record_set_max_early_data_size"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_set_max_early_data_size/"
description: "gnutls_record_set_max_early_data_size – API function"
---

<p>gnutls_record_set_max_early_data_size – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_record_set_max_early_data_size(gnutls_session_t session, size_t size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>size_t size</dt> 
<dd>is the new size</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function sets the maximum early data size in this connection. This property can only be set to servers. The client may be provided with the maximum allowed size through the &quot;early_data&quot; extension of the NewSessionTicket handshake message.</p> <h2>RETURNS</h2>
<p>On success, <b>GNUTLS_E_SUCCESS</b> (0) is returned, otherwise a negative error code is returned.</p> <h2>SINCE</h2>
<p>3.6.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
