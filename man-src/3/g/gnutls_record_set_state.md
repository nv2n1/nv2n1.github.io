---
title: "gnutls_record_set_state(3)"
name: "gnutls_record_set_state"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_set_state/"
description: "gnutls_record_set_state – API function"
---

<p>gnutls_record_set_state – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_record_set_state(gnutls_session_t session, unsigned read, const unsigned char [8] seq_number);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type</dd> 
<dt>unsigned read</dt> 
<dd>if non-zero the read parameters are returned, otherwise the write</dd> 
<dt>const unsigned char [8] seq_number</dt> 
<dd>A 64-bit sequence number</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set the sequence number in the current record state. This function is useful if sending and receiving are offloaded from gnutls. That is, if <b>gnutls_record_get_state()</b> was used.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p>
<p>Since 3.4.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
