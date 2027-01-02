---
title: "shishi_prompt_password(3)"
name: "shishi_prompt_password"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_prompt_password/"
description: "shishi_prompt_password – API function"
---

<p>shishi_prompt_password – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_prompt_password(Shishi * handle, char ** s, const char * format, ...);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>char ** s</dt> 
<dd>pointer to newly allocated output string with read password.</dd> 
<dt>const char * format</dt> 
<dd><a href="/docs/linux/man/3-printf/">printf</a>(3) style format string.</dd> 
<dt>...</dt> 
<dd><a href="/docs/linux/man/3-printf/">printf</a>(3) style arguments.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Format and print a prompt, and read a password from user. The password is possibly converted (e.g., converted from Latin-1 to UTF-8, or processed using Stringprep profile) following any &quot;stringprocess&quot; keywords in configuration files.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
