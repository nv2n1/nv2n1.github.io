---

title: "gnutls_record_uncork(3)"
name: "gnutls_record_uncork"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_record_uncork/"
description: "gnutls_record_uncork – API function"
---

<p>gnutls_record_uncork – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_record_uncork(gnutls_session_t session, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>unsigned int flags</dt> 
<dd>Could be zero or <b>GNUTLS_RECORD_WAIT</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This resets the effect of <b>gnutls_record_cork()</b>, and flushes any pending data. If the <b>GNUTLS_RECORD_WAIT</b> flag is specified then this function will block until the data is sent or a fatal error occurs (i.e., the function will retry on <b>GNUTLS_E_AGAIN</b> and <b>GNUTLS_E_INTERRUPTED</b>).</p>
<p>If the flag <b>GNUTLS_RECORD_WAIT</b> is not specified and the function is interrupted then the <b>GNUTLS_E_AGAIN</b> or <b>GNUTLS_E_INTERRUPTED</b> errors will be returned. To obtain the data left in the corked buffer use <b>gnutls_record_check_corked()</b>.</p> <h2>RETURNS</h2>
<p>On success the number of transmitted data is returned, or otherwise a negative error code.</p> <h2>SINCE</h2>
<p>3.1.9</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
