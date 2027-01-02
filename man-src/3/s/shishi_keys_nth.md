---
title: "shishi_keys_nth(3)"
name: "shishi_keys_nth"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_keys_nth/"
description: "shishi_keys_nth – API function"
---

<p>shishi_keys_nth – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
const Shishi_key * shishi_keys_nth(Shishi_keys * keys, int keyno);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_keys * keys</dt> 
<dd>key set handle as allocated by <b>shishi_keys()</b>.</dd> 
<dt>int keyno</dt> 
<dd>integer indicating requested key in key set.</dd>
</dl> <h2>GET THE N</h2>
<p>th ticket in key set.</p> <h2>RETURN VALUE</h2>
<p>Returns a key handle to the keyno:th key in the key set, or NULL if <i>keys</i> is invalid or <i>keyno</i> is out of bounds. The first key is <i>keyno</i> 0, the second key <i>keyno</i> 1, and so on.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
