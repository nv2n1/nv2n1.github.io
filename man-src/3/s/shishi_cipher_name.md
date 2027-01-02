---
title: "shishi_cipher_name(3)"
name: "shishi_cipher_name"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_cipher_name/"
description: "shishi_cipher_name – API function"
---

<p>shishi_cipher_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
const char * shishi_cipher_name(int32_t type);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int32_t type</dt> 
<dd>encryption type, see Shishi_etype.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Read humanly readable string for cipher.</p> <h2>RETURN VALUE</h2>
<p>Return name of encryption type, e.g. &quot;des3-cbc-sha1-kd&quot;, as defined in the standards.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
