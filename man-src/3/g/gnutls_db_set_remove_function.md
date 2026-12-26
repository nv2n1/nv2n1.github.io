---

title: "gnutls_db_set_remove_function(3)"
name: "gnutls_db_set_remove_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_db_set_remove_function/"
description: "gnutls_db_set_remove_function – API function"
---

<p>gnutls_db_set_remove_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_db_set_remove_function(gnutls_session_t session, gnutls_db_remove_func rem_func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_session_t session</dt> 
<dd>is a <b>gnutls_session_t</b> type.</dd> 
<dt>gnutls_db_remove_func rem_func</dt> 
<dd>is the function.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the function that will be used to remove data from the resumed sessions database. This function must return 0 on success.</p>
<p>The first argument to <i>rem_func</i> will be null unless <b>gnutls_db_set_ptr()</b> has been called.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
