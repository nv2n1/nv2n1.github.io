---
title: "dane_query_status(3)"
name: "dane_query_status"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dane_query_status/"
description: "dane_query_status – API function"
---

<p>dane_query_status – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dane.h&gt;
dane_query_status_t dane_query_status(dane_query_t q);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dane_query_t q</dt> 
<dd>The query result structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will return the status of the query response. See <b>dane_query_status_t</b> for the possible types.</p> <h2>RETURNS</h2>
<p>The status type.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
