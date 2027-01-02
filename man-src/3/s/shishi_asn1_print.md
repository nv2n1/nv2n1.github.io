---
title: "shishi_asn1_print(3)"
name: "shishi_asn1_print"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_asn1_print/"
description: "shishi_asn1_print – API function"
---

<p>shishi_asn1_print – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
void shishi_asn1_print(Shishi * handle, Shishi_asn1 node, FILE * fh);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 node</dt> 
<dd>ASN.1 data that have field to extract.</dd> 
<dt>FILE * fh</dt> 
<dd>file descriptor to print to, e.g. stdout.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Print ASN.1 structure in human readable form, typically for debugging purposes.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
