---
title: "shishi_safe_done(3)"
name: "shishi_safe_done"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_safe_done/"
description: "shishi_safe_done – API function"
---

<p>shishi_safe_done – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_safe_done(Shishi_safe * safe);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_safe * safe</dt> 
<dd>structure that holds information about SAFE exchange</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deallocate resources associated with SAFE exchange. This should be called by the application when it no longer need to utilize the SAFE exchange handle.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
