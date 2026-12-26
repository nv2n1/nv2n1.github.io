---

title: "gnutls_db_set_cache_expiration(3)"
name: "gnutls_db_set_cache_expiration"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_db_set_cache_expiration/"
description: "gnutls_db_set_cache_expiration – API function"
---

<p>gnutls_db_set_cache_expiration – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_db_set_cache_expiration(gnutls_session_t session, int seconds);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>int seconds</dt> 
<dd>is the number of seconds.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the expiration time for resumed sessions. The default is 21600 (6 hours) at the time of writing.</p>
<p>The maximum value that can be set using this function is 604800 (7 days).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
