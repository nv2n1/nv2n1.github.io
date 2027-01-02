---
title: "shishi_tkts_find(3)"
name: "shishi_tkts_find"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tkts_find/"
description: "shishi_tkts_find – API function"
---

<p>shishi_tkts_find – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
Shishi_tkt * shishi_tkts_find(Shishi_tkts * tkts, Shishi_tkts_hint * hint);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_tkts * tkts</dt> 
<dd>ticket set handle as allocated by <b>shishi_tkts()</b>.</dd> 
<dt>Shishi_tkts_hint * hint</dt> 
<dd>structure with characteristics of ticket to be found.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Search the ticketset sequentially (from ticket number 0 through all tickets in the set) for a ticket that fits the given characteristics. If a ticket is found, the hint-&gt;startpos field is updated to point to the next ticket in the set, so this function can be called repeatedly with the same hint argument in order to find all tickets matching a certain criterium. Note that if tickets are added to, or removed from, the ticketset during a query with the same hint argument, the hint-&gt;startpos field must be updated appropriately.</p> <h2>HERE IS HOW YOU WOULD TYPICALLY USE THIS FUNCTION</h2>
<p>Shishi_tkts_hint hint;</p>
<p>Shishi_tkt tkt;</p>

<p>memset(&amp;hint, 0, sizeof(hint));</p>
<p>hint.server = &quot;imap/mail.example.org&quot;;</p>
<p>tkt = shishi_tkts_find (shishi_tkts_default(handle), &amp;hint);</p>
<p>if (!tkt)</p>
<p>printf(&quot;No ticket found...0);</p>
<p>else</p>
<p>do_something_with_ticket (tkt);</p> <h2>RETURN VALUE</h2>
<p>Returns a ticket if found, or NULL if no further matching tickets could be found.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
