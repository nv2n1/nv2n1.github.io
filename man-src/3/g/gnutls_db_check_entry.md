---

title: "gnutls_db_check_entry(3)"
name: "gnutls_db_check_entry"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_db_check_entry/"
description: "gnutls_db_check_entry – API function"
---

<p>gnutls_db_check_entry – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_db_check_entry(gnutls_session_t session, gnutls_datum_t session_entry);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_datum_t session_entry</dt> 
<dd>is the session data (not key)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function has no effect.</p> <h2>RETURNS</h2>
<p>Returns <b>GNUTLS_E_EXPIRED</b>, if the database entry has expired or 0 otherwise.</p> <h2>DEPRECATED</h2>
<p>This function is deprecated.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
