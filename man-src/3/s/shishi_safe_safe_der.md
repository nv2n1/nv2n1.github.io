---
title: "shishi_safe_safe_der(3)"
name: "shishi_safe_safe_der"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_safe_safe_der/"
description: "shishi_safe_safe_der – API function"
---

<p>shishi_safe_safe_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_safe_safe_der(Shishi_safe * safe, char ** out, size_t * outlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_safe * safe</dt> 
<dd>safe as allocated by <b>shishi_safe()</b>.</dd> 
<dt>char ** out</dt> 
<dd>output array with newly allocated DER encoding of SAFE.</dd> 
<dt>size_t * outlen</dt> 
<dd>length of output array with DER encoding of SAFE.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>DER encode SAFE structure. Typically <b>shishi_safe_build()</b> is used to build the SAFE structure first. <i>out</i> is allocated by this function, and it is the responsibility of caller to deallocate it.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
