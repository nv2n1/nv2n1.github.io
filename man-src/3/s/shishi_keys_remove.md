---
title: "shishi_keys_remove(3)"
name: "shishi_keys_remove"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_keys_remove/"
description: "shishi_keys_remove – API function"
---

<p>shishi_keys_remove – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_keys_remove(Shishi_keys * keys, int keyno);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_keys * keys</dt> 
<dd>key set handle as allocated by <b>shishi_keys()</b>.</dd> 
<dt>int keyno</dt> 
<dd>key number of key in the set to remove. The first key is key number 0.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Remove a key, indexed by <i>keyno</i>, in given key set.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
