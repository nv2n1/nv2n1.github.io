---
title: "shishi_ap(3)"
name: "shishi_ap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ap/"
description: "shishi_ap – API function"
---

<p>shishi_ap – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_ap(Shishi * handle, Shishi_ap ** ap);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_ap ** ap</dt> 
<dd>pointer to new structure that holds information about AP exchange</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create a new AP exchange with a random subkey of the default encryption type from configuration. Note that there is no guarantee that the receiver will understand that key type, you should probably use <b>shishi_ap_etype()</b> or <b>shishi_ap_nosubkey()</b> instead. In the future, this function will likely behave as <b>shishi_ap_nosubkey()</b> and <b>shishi_ap_nosubkey()</b> will be removed.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
