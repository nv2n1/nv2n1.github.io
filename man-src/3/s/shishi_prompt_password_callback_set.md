---
title: "shishi_prompt_password_callback_set(3)"
name: "shishi_prompt_password_callback_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_prompt_password_callback_set/"
description: "shishi_prompt_password_callback_set – API function"
---

<p>shishi_prompt_password_callback_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_prompt_password_callback_set(Shishi * handle, shishi_prompt_password_func cb);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>shishi_prompt_password_func cb</dt> 
<dd>function pointer to application password callback, a <b>shishi_prompt_password_func</b> type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set a callback function that will be used by <b>shishi_prompt_password()</b> to query the user for a password. The function pointer can be retrieved using <b>shishi_prompt_password_callback_get()</b>.</p>
<p>The <i>cb</i> function should follow the <b>shishi_prompt_password_func</b> prototype:</p>
<p>int prompt_password (Shishi * <i>handle</i>, char **<i>s</i>, const char *<i>format</i>, va_list <i>ap</i>);</p>
<p>If the function returns 0, the <i>s</i> variable should contain a newly allocated string with the password read from the user.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
