---

title: "asn1_read_tag(3)"
name: "asn1_read_tag"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_read_tag/"
description: "asn1_read_tag – API function"
---

<p>asn1_read_tag – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_read_tag(asn1_node_const root, const
    char * name, int * tagValue, int *
    classValue);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node_const root</dt> 
<dd>pointer to a structure</dd> 
<dt>const char * name</dt> 
<dd>the name of the element inside a structure.</dd> 
<dt>int * tagValue</dt> 
<dd>variable that will contain the TAG value.</dd> 
<dt>int * classValue</dt> 
<dd>variable that will specify the TAG type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the TAG and the CLASS of one element inside a structure. CLASS can have one of these constants: <b>ASN1_CLASS_APPLICATION</b>, <b>ASN1_CLASS_UNIVERSAL</b>, <b>ASN1_CLASS_PRIVATE</b> or <b>ASN1_CLASS_CONTEXT_SPECIFIC</b>.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if successful, <b>ASN1_ELEMENT_NOT_FOUND</b> if <br/> <i>name</i> is not a valid element.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
