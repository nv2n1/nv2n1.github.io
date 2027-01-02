---
title: "shishi_checksum_parse(3)"
name: "shishi_checksum_parse"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_checksum_parse/"
description: "shishi_checksum_parse – API function"
---

<p>shishi_checksum_parse – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_checksum_parse(const char * checksum);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * checksum</dt> 
<dd>name of checksum type, e.g. &quot;hmac-sha1-96-aes256&quot;.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get checksum number by parsing a string.</p> <h2>RETURN VALUE</h2>
<p>Return checksum type, see Shishi_cksumtype, corresponding to a string.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
