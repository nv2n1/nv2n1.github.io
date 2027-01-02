---
title: "shishi_random_to_key(3)"
name: "shishi_random_to_key"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_random_to_key/"
description: "shishi_random_to_key – API function"
---

<p>shishi_random_to_key – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_random_to_key(Shishi * handle, int32_t keytype, const char * rnd, size_t rndlen, Shishi_key * outkey);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>int32_t keytype</dt> 
<dd>cryptographic encryption type, see Shishi_etype.</dd> 
<dt>const char * rnd</dt> 
<dd>input array with random data.</dd> 
<dt>size_t rndlen</dt> 
<dd>length of input array with random data.</dd> 
<dt>Shishi_key * outkey</dt> 
<dd>allocated key handle that will contain new key.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Derive key from random data for specified key type, and set the type and value in the given key to the computed values.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
