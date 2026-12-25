---

title: "asn1_delete_structure2(3)"
name: "asn1_delete_structure2"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_delete_structure2/"
description: "asn1_delete_structure2 – API function"
---

<p>asn1_delete_structure2 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_delete_structure2(asn1_node * structure,
    unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node * structure</dt> 
<dd>pointer to the structure that you want to delete.</dd> 
<dt>unsigned int flags</dt> 
<dd>additional flags (see <b>ASN1_DELETE_FLAG_ZEROIZE</b>)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deletes the structure * <i>structure</i> . At the end, * <i>structure</i> is set to NULL.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if successful, <b>ASN1_ELEMENT_NOT_FOUND</b> if * <i>structure</i> was NULL.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
