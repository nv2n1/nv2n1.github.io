---
title: "shishi_authorized_p(3)"
name: "shishi_authorized_p"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_authorized_p/"
description: "shishi_authorized_p – API function"
---

<p>shishi_authorized_p – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_authorized_p(Shishi * handle, Shishi_tkt * tkt, const char * authzname);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_tkt * tkt</dt> 
<dd>input variable with ticket info.</dd> 
<dt>const char * authzname</dt> 
<dd>authorization name.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Simplistic authorization of <i>authzname</i> against encrypted client principal name inside ticket. For &quot;basic&quot; authentication type, the principal name must coincide with <i>authzname</i>. The &quot;k5login&quot; authentication type attempts the MIT/Heimdal method of parsing the file &quot;~/.k5login&quot; for additional equivalence names.</p> <h2>RETURN VALUE</h2>
<p>Returns 1 if <i>authzname</i> is authorized for services by the encrypted principal, and 0 otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
