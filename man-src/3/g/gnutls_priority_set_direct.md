---

title: "gnutls_priority_set_direct(3)"
name: "gnutls_priority_set_direct"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_priority_set_direct/"
description: "gnutls_priority_set_direct – API function"
---

<p>gnutls_priority_set_direct – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_priority_set_direct(gnutls_session_t session, const char * priorities, const char ** err_pos);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>const char * priorities</dt> 
<dd>is a string describing priorities</dd> 
<dt>const char ** err_pos</dt> 
<dd>In case of an error this will have the position in the string the error occurred</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the priorities to use on the ciphers, key exchange methods, and macs. This function avoids keeping a priority cache and is used to directly set string priorities to a TLS session. For documentation check the <b>gnutls_priority_init()</b>.</p>
<p>To use a reasonable default, consider using <b>gnutls_set_default_priority()</b>, or <b>gnutls_set_default_priority_append()</b> instead of this function.</p> <h2>RETURNS</h2>
<p>On syntax error <b>GNUTLS_E_INVALID_REQUEST</b> is returned, <b>GNUTLS_E_SUCCESS</b> on success, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
