---

title: "gnutls_priority_init(3)"
name: "gnutls_priority_init"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_priority_init/"
description: "gnutls_priority_init – API function"
---

<p>gnutls_priority_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_priority_init(gnutls_priority_t * priority_cache, const char * priorities, const char ** err_pos);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_priority_t * priority_cache</dt> 
<dd>is a <b>gnutls_priority_t</b> type.</dd> 
<dt>const char * priorities</dt> 
<dd>is a string describing priorities (may be <b>NULL</b>)</dd> 
<dt>const char ** err_pos</dt> 
<dd>In case of an error this will have the position in the string the error occurred</dd>
</dl> <h2>DESCRIPTION</h2>
<p>For applications that do not modify their crypto settings per release, consider using <b>gnutls_priority_init2()</b> with <b>GNUTLS_PRIORITY_INIT_DEF_APPEND</b> flag instead. We suggest to use centralized crypto settings handled by the GnuTLS library, and applications modifying the default settings to their needs.</p>
<p>This function is identical to <b>gnutls_priority_init2()</b> with zero flags.</p>
<p>A <b>NULL</b> <i>priorities</i> string indicates the default priorities to be used (this is available since GnuTLS 3.3.0).</p> <h2>RETURNS</h2>
<p>On syntax error <b>GNUTLS_E_INVALID_REQUEST</b> is returned, <b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
