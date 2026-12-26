---

title: "gnutls_record_disable_padding(3)"
name: "gnutls_record_disable_padding"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_disable_padding/"
description: "gnutls_record_disable_padding – API function"
---

<p>gnutls_record_disable_padding – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_record_disable_padding(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Used to disabled padding in TLS 1.0 and above. Normally you do not need to use this function, but there are buggy clients that complain if a server pads the encrypted data. This of course will disable protection against statistical attacks on the data.</p>
<p>This function is defunct since 3.1.7. Random padding is disabled by default unless requested using <b>gnutls_record_send_range()</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
