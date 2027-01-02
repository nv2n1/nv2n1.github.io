---
title: "shishi_tkt_invalid_p(3)"
name: "shishi_tkt_invalid_p"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tkt_invalid_p/"
description: "shishi_tkt_invalid_p – API function"
---

<p>shishi_tkt_invalid_p – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_tkt_invalid_p(Shishi_tkt * tkt);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_tkt * tkt</dt> 
<dd>input variable with ticket info.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Determine if ticket is invalid.</p>
<p>The INVALID flag indicates that a ticket is invalid. Application servers MUST reject tickets which have this flag set. A postdated ticket will be issued in this form. Invalid tickets MUST be validated by the KDC before use, by presenting them to the KDC in a TGS request with the VALIDATE option specified. The KDC will only validate tickets after their starttime has passed. The validation is required so that postdated tickets which have been stolen before their starttime can be rendered permanently invalid (through a hot-list mechanism).</p> <h2>RETURN VALUE</h2>
<p>Returns non-0 iff invalid flag is set in ticket.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
