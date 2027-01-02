---
title: "shishi_tkt_lastreqc(3)"
name: "shishi_tkt_lastreqc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_tkt_lastreqc/"
description: "shishi_tkt_lastreqc – API function"
---

<p>shishi_tkt_lastreqc – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
time_t shishi_tkt_lastreqc(Shishi_tkt * tkt, Shishi_lrtype lrtype);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_tkt * tkt</dt> 
<dd>input variable with ticket info.</dd> 
<dt>Shishi_lrtype lrtype</dt> 
<dd>lastreq type to extract, see Shishi_lrtype. E.g., SHISHI_LRTYPE_LAST_REQUEST.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extract C time corresponding to given lastreq type field in the ticket.</p> <h2>RETURN VALUE</h2>
<p>Returns C time interpretation of the specified lastreq field, or (time_t) -1.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
