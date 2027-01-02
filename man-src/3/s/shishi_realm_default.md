---
title: "shishi_realm_default(3)"
name: "shishi_realm_default"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_realm_default/"
description: "shishi_realm_default – API function"
---

<p>shishi_realm_default – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
const char * shishi_realm_default(Shishi * handle);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Determines name of default realm, i.e., the name of whatever realm the library will use whenever an explicit realm is not stated during a library call.</p> <h2>RETURN VALUE</h2>
<p>Returns the default realm in use by the library. Not a copy, so do not modify or deallocate the returned string.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
