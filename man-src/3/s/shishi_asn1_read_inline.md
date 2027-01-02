---
title: "shishi_asn1_read_inline(3)"
name: "shishi_asn1_read_inline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_asn1_read_inline/"
description: "shishi_asn1_read_inline – API function"
---

<p>shishi_asn1_read_inline – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_asn1_read_inline(Shishi * handle, Shishi_asn1 node, const char * field, char * data, size_t * datalen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 node</dt> 
<dd>ASN.1 variable to read field from.</dd> 
<dt>const char * field</dt> 
<dd>name of field in <i>node</i> to read.</dd> 
<dt>char * data</dt> 
<dd>pre-allocated output buffer that will hold ASN.1 field data.</dd> 
<dt>size_t * datalen</dt> 
<dd>on input, maximum size of output buffer, on output, actual size of output buffer.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extract data stored in a ASN.1 field into a fixed size buffer allocated by caller.</p>
<p>Note that since it is difficult to predict the length of the field, it is often better to use <b>shishi_asn1_read()</b> instead.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK if successful, SHISHI_ASN1_NO_ELEMENT if the element do not exist, SHISHI_ASN1_NO_VALUE if the field has no value, or SHISHI_ASN1_ERROR otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
