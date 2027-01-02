---
title: "shishi_ctime(3)"
name: "shishi_ctime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_ctime/"
description: "shishi_ctime – API function"
---

<p>shishi_ctime – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_ctime(Shishi * handle, Shishi_asn1 node, const char * field, time_t * t);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 node</dt> 
<dd>ASN.1 structure to read field from.</dd> 
<dt>const char * field</dt> 
<dd>Name of field in <i>node</i> to read.</dd> 
<dt>time_t * t</dt> 
<dd>Pointer to a C-time valued integer, being updated with the time value to be extracted.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extracts time information from an ASN.1 structure <i>node</i>, and from an arbitrary element <i>field</i> of that structure.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>SHISHI_OK</b> if successful, <b>SHISHI_ASN1_NO_ELEMENT</b> if the element does not exist, <b>SHISHI_ASN1_NO_VALUE</b> if the field has no value. In all other cases, <b>SHISHI_ASN1_ERROR</b> is returned.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
