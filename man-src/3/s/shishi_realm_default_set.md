---
title: "shishi_realm_default_set(3)"
name: "shishi_realm_default_set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_realm_default_set/"
description: "shishi_realm_default_set – API function"
---

<p>shishi_realm_default_set – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_realm_default_set(Shishi * handle, const char * realm);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle created by <b>shishi_init()</b>.</dd> 
<dt>const char * realm</dt> 
<dd>String stating a new default realm name, or <b>NULL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the default realm used by the library; or, with <i>realm</i> set to <b>NULL</b>, resets the library realm setting to that name selected by configuration for default value.</p>
<p>The string is copied into the library, so you can dispose of the content in <i>realm</i> immediately after calling this function.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
