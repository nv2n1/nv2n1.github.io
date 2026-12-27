---
title: "gnutls_anti_replay_set_add_function(3)"
name: "gnutls_anti_replay_set_add_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_anti_replay_set_add_function/"
description: "gnutls_anti_replay_set_add_function – API function"
---

<p>gnutls_anti_replay_set_add_function – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_anti_replay_set_add_function(gnutls_anti_replay_t anti_replay, gnutls_db_add_func add_func);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_anti_replay_t anti_replay</dt> 
<dd>is a <b>gnutls_anti_replay_t</b> type.</dd> 
<dt>gnutls_db_add_func add_func</dt> 
<dd>is the function.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the function that will be used to store an entry if it is not already present in the resumed sessions database. This function returns 0 if the entry is successfully stored, and a negative error code otherwise. In particular, if the entry is found in the database, it returns <b>GNUTLS_E_DB_ENTRY_EXISTS</b>.</p>
<p>The arguments to the <i>add_func</i> are: - <b>ptr</b>: the pointer set with <b>gnutls_anti_replay_set_ptr()</b> - <b>exp_time</b>: the expiration time of the entry - <b>key</b>: a pointer to the key - <b>data</b>: a pointer to data to store</p>
<p>The data set by this function can be examined using <b>gnutls_db_check_entry_expire_time()</b> and <b>gnutls_db_check_entry_time()</b>.</p> <h2>SINCE</h2>
<p>3.6.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
