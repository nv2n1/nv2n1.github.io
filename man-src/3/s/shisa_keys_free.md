---
title: "shisa_keys_free(3)"
name: "shisa_keys_free"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shisa_keys_free/"
description: "shisa_keys_free – API function"
---

<p>shisa_keys_free – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shisa.h&gt;
void shisa_keys_free(Shisa * dbh, Shisa_key ** keys, size_t nkeys);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shisa * dbh</dt> 
<dd>Shisa library handle created by <b>shisa()</b>.</dd> 
<dt>Shisa_key ** keys</dt> 
<dd>Pointer to an array of Shisa key structures.</dd> 
<dt>size_t nkeys</dt> 
<dd>Number of key elements in the array <i>keys</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deallocates each key element in the array <i>keys</i> of Shisa database keys, using repeated calls to <b>shisa_key_free()</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
