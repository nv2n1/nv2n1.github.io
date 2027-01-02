---
title: "shishi_kdcreq_set_etype(3)"
name: "shishi_kdcreq_set_etype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdcreq_set_etype/"
description: "shishi_kdcreq_set_etype – API function"
---

<p>shishi_kdcreq_set_etype – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdcreq_set_etype(Shishi * handle, Shishi_asn1 kdcreq, int32_t * etype, int netype);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 kdcreq</dt> 
<dd>KDC-REQ variable to set etype field in.</dd> 
<dt>int32_t * etype</dt> 
<dd>input array with encryption types.</dd> 
<dt>int netype</dt> 
<dd>number of elements in input array with encryption types.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the list of supported or wanted encryption types in the request. The list should be sorted in priority order.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
