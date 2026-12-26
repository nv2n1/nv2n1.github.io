---

title: "gnutls_session_get_desc(3)"
name: "gnutls_session_get_desc"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_session_get_desc/"
description: "gnutls_session_get_desc – API function"
---

<p>gnutls_session_get_desc – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
char * gnutls_session_get_desc(gnutls_session_t session);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a gnutls session</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns a string describing the current session. The string is null terminated and allocated using <b>gnutls_malloc()</b>.</p>
<p>If initial negotiation is not complete when this function is called, <b>NULL</b> will be returned.</p> <h2>RETURNS</h2>
<p>a description of the protocols and algorithms in the current session.</p> <h2>SINCE</h2>
<p>3.1.10</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
