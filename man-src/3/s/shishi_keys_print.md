---
title: "shishi_keys_print(3)"
name: "shishi_keys_print"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_keys_print/"
description: "shishi_keys_print – API function"
---

<p>shishi_keys_print – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_keys_print(Shishi_keys * keys, FILE * fh);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi_keys * keys</dt> 
<dd>key set to print.</dd> 
<dt>FILE * fh</dt> 
<dd>file handle, open for writing, to print keys to.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Print all keys in set using shishi_key_print.</p> <h2>RETURNS</h2>
<p>Returns <b>SHISHI_OK</b> on success.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
