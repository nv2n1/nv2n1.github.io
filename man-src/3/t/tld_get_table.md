---
title: "tld_get_table(3)"
name: "tld_get_table"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tld_get_table/"
description: "tld_get_table – API function"
---

<p>tld_get_table – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tld.h&gt;
const Tld_table * tld_get_table(const char * tld, const Tld_table ** tables);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * tld</dt> 
<dd>TLD name (e.g. &quot;com&quot;) as zero terminated ASCII byte string.</dd> 
<dt>const Tld_table ** tables</dt> 
<dd>Zero terminated array of <b>Tld_table</b> info-structures for TLDs.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get the TLD table for a named TLD by searching through the given TLD table array.</p>
<p>Return value: Return structure corresponding to TLD <i>tld</i> by going thru <i>tables</i> , or return <b>NULL</b> if no such structure is found.</p> <h2>DESCRIPTION</h2>
<p>Get the TLD table for a named TLD by searching through the given TLD table array.</p>
<p>Return value: Return structure corresponding to TLD <i>tld</i> by going thru <i>tables</i> , or return <b>NULL</b> if no such structure is found.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;help-libidn@gnu.org&gt;. <br/> General guidelines for reporting bugs: https://www.gnu.org/gethelp/ <br/> GNU Libidn home page: https://www.gnu.org/software/libidn/</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libidn</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libidn</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libidn</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libidn/manual/</b></dd>
</dl>
