---
title: "shishi_resolv_free(3)"
name: "shishi_resolv_free"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_resolv_free/"
description: "shishi_resolv_free – API function"
---

<p>shishi_resolv_free – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_resolv_free(Shishi_dns rrs);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_dns rrs</dt> 
<dd>List of DNS RRs as returned by <b>shishi_resolv()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deallocates a list of DNS resource records returned by a call to <b>shishi_resolv()</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
