---
title: "shishi_n_fold(3)"
name: "shishi_n_fold"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_n_fold/"
description: "shishi_n_fold – API function"
---

<p>shishi_n_fold – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_n_fold(Shishi * handle, const char * in, size_t inlen, char * out, size_t outlen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>const char * in</dt> 
<dd>input array with data to decrypt.</dd> 
<dt>size_t inlen</dt> 
<dd>size of input array with data to decrypt (&quot;M&quot;).</dd> 
<dt>char * out</dt> 
<dd>output array with decrypted data.</dd> 
<dt>size_t outlen</dt> 
<dd>size of output array (&quot;N&quot;).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Fold data into a fixed length output array, with the intent to give each input bit approximately equal weight in determining the value of each output bit.</p>
<p>The algorithm is from &quot;A Better Key Schedule For DES-like Ciphers&quot; by Uri Blumenthal and Steven M. Bellovin, http://www.research.att.com/~smb/papers/ides.pdf, although the sample vectors provided by the paper are incorrect.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> iff successful.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
