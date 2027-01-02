---
title: "shishi_tkt_postdated_p(3)"
name: "shishi_tkt_postdated_p"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tkt_postdated_p/"
description: "shishi_tkt_postdated_p – API function"
---

<p>shishi_tkt_postdated_p – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_tkt_postdated_p(Shishi_tkt * tkt);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_tkt * tkt</dt> 
<dd>input variable with ticket info.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Determine if ticket is postdated.</p>
<p>The POSTDATED flag indicates that a ticket has been postdated. The application server can check the authtime field in the ticket to see when the original authentication occurred. Some services MAY choose to reject postdated tickets, or they may only accept them within a certain period after the original authentication. When the KDC issues a POSTDATED ticket, it will also be marked as INVALID, so that the application client MUST present the ticket to the KDC to be validated before use.</p> <h2>RETURN VALUE</h2>
<p>Returns non-0 iff postdated flag is set in ticket.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
