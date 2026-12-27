---
title: "dane_query_entries(3)"
name: "dane_query_entries"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dane_query_entries/"
description: "dane_query_entries – API function"
---

<p>dane_query_entries – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dane.h&gt;
unsigned int dane_query_entries(dane_query_t q);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dane_query_t q</dt> 
<dd>The query result structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the number of entries in a query.</p> <h2>RETURNS</h2>
<p>The number of entries.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
