---
title: "shishi_dr(3)"
name: "shishi_dr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_dr/"
description: "shishi_dr – API function"
---

<p>shishi_dr – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_dr(Shishi * handle, Shishi_key * key, const char * prfconstant, size_t prfconstantlen, char * derivedrandom, size_t derivedrandomlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_key * key</dt> 
<dd>input array with cryptographic key to use.</dd> 
<dt>const char * prfconstant</dt> 
<dd>input array with the constant string.</dd> 
<dt>size_t prfconstantlen</dt> 
<dd>size of input array with the constant string.</dd> 
<dt>char * derivedrandom</dt> 
<dd>output array with derived random data.</dd> 
<dt>size_t derivedrandomlen</dt> 
<dd>size of output array with derived random data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Derive &quot;random&quot; data from a key and a constant thusly: DR(KEY, PRFCONSTANT) = TRUNCATE(DERIVEDRANDOMLEN, SHISHI_ENCRYPT(KEY, PRFCONSTANT)).</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
