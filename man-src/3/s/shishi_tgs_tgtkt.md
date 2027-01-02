---
title: "shishi_tgs_tgtkt(3)"
name: "shishi_tgs_tgtkt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tgs_tgtkt/"
description: "shishi_tgs_tgtkt – API function"
---

<p>shishi_tgs_tgtkt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
Shishi_tkt * shishi_tgs_tgtkt(Shishi_tgs * tgs);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_tgs * tgs</dt> 
<dd>structure that holds information about TGS exchange</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get Ticket-granting-ticket from TGS exchange.</p> <h2>RETURN VALUE</h2>
<p>Returns the ticket-granting-ticket used in the TGS exchange, or NULL if not yet set or an error occurred.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
