---
title: "shishi_resolv(3)"
name: "shishi_resolv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_resolv/"
description: "shishi_resolv – API function"
---

<p>shishi_resolv – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
Shishi_dns shishi_resolv(const char * zone, uint16_t querytype);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * zone</dt> 
<dd>Domain name of authentication zone, e.g. &quot;EXAMPLE.ORG&quot;</dd> 
<dt>uint16_t querytype</dt> 
<dd>Type of domain data to query for.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Queries the DNS resolver for data of type <i>querytype</i> about the domain name <i>zone</i>. Currently, the types <b>SHISHI_DNS_TXT</b> and <b>SHISHI_DNS_SRV</b> are the only supported kinds.</p>
<p>After its use, the returned list should be deallocated by a call to <b>shishi_resolv_free()</b>.</p> <h2>RETURN VALUE</h2>
<p>Returns a linked list of DNS resource records, or <b>NULL</b> if the query failed.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
