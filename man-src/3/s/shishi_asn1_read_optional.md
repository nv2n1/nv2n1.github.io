---
title: "shishi_asn1_read_optional(3)"
name: "shishi_asn1_read_optional"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_asn1_read_optional/"
description: "shishi_asn1_read_optional – API function"
---

<p>shishi_asn1_read_optional – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_asn1_read_optional(Shishi * handle, Shishi_asn1 node, const char * field, char ** data, size_t * datalen);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>shishi handle as allocated by <b>shishi_init()</b>.</dd> 
<dt>Shishi_asn1 node</dt> 
<dd>ASN.1 variable to read field from.</dd> 
<dt>const char * field</dt> 
<dd>name of field in <i>node</i> to read.</dd> 
<dt>char ** data</dt> 
<dd>newly allocated output buffer that will hold ASN.1 field data.</dd> 
<dt>size_t * datalen</dt> 
<dd>actual size of output buffer.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extract data stored in a ASN.1 field into a newly allocated buffer. If the field does not exist (i.e., SHISHI_ASN1_NO_ELEMENT), this function set datalen to 0 and succeeds. Can be useful to read ASN.1 fields which are marked OPTIONAL in the grammar, if you want to avoid special error handling in your code.</p> <h2>RETURN VALUE</h2>
<p>Returns SHISHI_OK if successful, SHISHI_ASN1_NO_VALUE if the field has no value, or SHISHI_ASN1_ERROR otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
