---
title: "shishi_randomize(3)"
name: "shishi_randomize"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_randomize/"
description: "shishi_randomize – API function"
---

<p>shishi_randomize – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_randomize(Shishi * handle, int strong, void * data, size_t datalen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>int strong</dt> 
<dd>0 iff operation should not block, non-0 for very strong randomness.</dd> 
<dt>void * data</dt> 
<dd>output array to be filled with random data.</dd> 
<dt>size_t datalen</dt> 
<dd>size of output array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Store cryptographically random data of given size in the provided buffer.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
