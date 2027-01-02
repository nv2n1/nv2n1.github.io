---
title: "shishi_derive_default_salt(3)"
name: "shishi_derive_default_salt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_derive_default_salt/"
description: "shishi_derive_default_salt – API function"
---

<p>shishi_derive_default_salt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_derive_default_salt(Shishi * handle, const char * name, char ** salt);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>const char * name</dt> 
<dd>principal name of user.</dd> 
<dt>char ** salt</dt> 
<dd>output variable with newly allocated salt string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Derive the default salt from a principal. The default salt is the concatenation of the decoded realm and the principal.</p> <h2>RETURN VALUE</h2>
<p>Return SHISHI_OK if successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
