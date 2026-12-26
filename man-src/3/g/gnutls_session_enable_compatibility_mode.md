---

title: "gnutls_session_enable_compatibility_mode(3)"
name: "gnutls_session_enable_compatibility_mode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_enable_compatibility_mode/"
description: "gnutls_session_enable_compatibility_mode – API function"
---

<p>gnutls_session_enable_compatibility_mode – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_session_enable_compatibility_mode(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function can be used to disable certain (security) features in TLS in order to maintain maximum compatibility with buggy clients. Because several trade-offs with security are enabled, if required they will be reported through the audit subsystem.</p>
<p>Normally only servers that require maximum compatibility with everything out there, need to call this function.</p>
<p>Note that this function must be called after any call to gnutls_priority functions.</p> <h2>SINCE</h2>
<p>2.1.4</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
