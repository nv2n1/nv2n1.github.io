---
title: "shishi_tkts_get(3)"
name: "shishi_tkts_get"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tkts_get/"
description: "shishi_tkts_get – API function"
---

<p>shishi_tkts_get – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
Shishi_tkt * shishi_tkts_get(Shishi_tkts * tkts, Shishi_tkts_hint * hint);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_tkts * tkts</dt> 
<dd>ticket set handle as allocated by <b>shishi_tkts()</b>.</dd> 
<dt>Shishi_tkts_hint * hint</dt> 
<dd>structure with characteristics of ticket to be found.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get a ticket matching given characteristics. This function first looks in the ticket set for a ticket, then tries to find a suitable TGT, possibly via an AS exchange, using <b>shishi_tkts_get_tgt()</b>, and then uses that TGT in a TGS exchange to get the ticket.</p>
<p>Currently this function does not implement cross realm logic.</p> <h2>RETURN VALUE</h2>
<p>Returns a ticket if found, or NULL if this function is unable to get the ticket.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
