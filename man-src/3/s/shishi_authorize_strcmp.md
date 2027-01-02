---
title: "shishi_authorize_strcmp(3)"
name: "shishi_authorize_strcmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_authorize_strcmp/"
description: "shishi_authorize_strcmp – API function"
---

<p>shishi_authorize_strcmp – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_authorize_strcmp(Shishi * handle, const char * principal, const char * authzname);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle allocated by <b>shishi_init()</b>.</dd> 
<dt>const char * principal</dt> 
<dd>string with desired principal name.</dd> 
<dt>const char * authzname</dt> 
<dd>authorization name.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Authorization of <i>authzname</i> against desired <i>principal</i> according to &quot;basic&quot; authentication, i.e., testing for identical strings.</p> <h2>RETURN VALUE</h2>
<p>Returns 1 if <i>authzname</i> is authorized for services by the encrypted principal, and 0 otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
