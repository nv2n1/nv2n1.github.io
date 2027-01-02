---
title: "shishi_tkts_new(3)"
name: "shishi_tkts_new"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tkts_new/"
description: "shishi_tkts_new – API function"
---

<p>shishi_tkts_new – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_tkts_new(Shishi_tkts * tkts, Shishi_asn1 ticket, Shishi_asn1 enckdcreppart, Shishi_asn1 kdcrep);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_tkts * tkts</dt> 
<dd>ticket set handle as allocated by <b>shishi_tkts()</b>.</dd> 
<dt>Shishi_asn1 ticket</dt> 
<dd>input ticket variable.</dd> 
<dt>Shishi_asn1 enckdcreppart</dt> 
<dd>input ticket detail variable.</dd> 
<dt>Shishi_asn1 kdcrep</dt> 
<dd>input KDC-REP variable.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allocate a new ticket and add it to the ticket set.</p>
<p>Note that <i>ticket</i>, <i>enckdcreppart</i> and <i>kdcrep</i> are stored by reference, so you must not de-allocate them before the ticket is removed from the ticket set and de-allocated.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
