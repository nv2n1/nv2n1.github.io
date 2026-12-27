---
title: "gnutls_db_check_entry_expire_time(3)"
name: "gnutls_db_check_entry_expire_time"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_db_check_entry_expire_time/"
description: "gnutls_db_check_entry_expire_time – API function"
---

<p>gnutls_db_check_entry_expire_time – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
time_t gnutls_db_check_entry_expire_time(gnutls_datum_t * entry);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_datum_t * entry</dt> 
<dd>is a pointer to a <b>gnutls_datum_t</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function returns the time that this entry will expire. It can be used for database entry expiration.</p> <h2>RETURNS</h2>
<p>The time this entry will expire, or zero on error.</p> <h2>SINCE</h2>
<p>3.6.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
