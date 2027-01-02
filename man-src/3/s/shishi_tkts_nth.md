---
title: "shishi_tkts_nth(3)"
name: "shishi_tkts_nth"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tkts_nth/"
description: "shishi_tkts_nth – API function"
---

<p>shishi_tkts_nth – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
Shishi_tkt * shishi_tkts_nth(Shishi_tkts * tkts, int ticketno);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_tkts * tkts</dt> 
<dd>ticket set handle as allocated by <b>shishi_tkts()</b>.</dd> 
<dt>int ticketno</dt> 
<dd>integer indicating requested ticket in ticket set.</dd>
</dl> <h2>GET THE N</h2>
<p>th ticket in ticket set.</p> <h2>RETURN VALUE</h2>
<p>Returns a ticket handle to the ticketno:th ticket in the ticket set, or NULL if ticket set is invalid or ticketno is out of bounds. The first ticket is ticketno 0, the second ticketno 1, and so on.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
