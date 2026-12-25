---

title: "asn1_expand_octet_string(3)"
name: "asn1_expand_octet_string"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_expand_octet_string/"
description: "asn1_expand_octet_string – API function"
---

<p>asn1_expand_octet_string – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_expand_octet_string(asn1_node_const
    definitions, asn1_node * element, const char *
    octetName, const char * objectName);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node_const definitions</dt> 
<dd>ASN1 definitions</dd> 
<dt>asn1_node * element</dt> 
<dd>pointer to an ASN1 structure</dd> 
<dt>const char * octetName</dt> 
<dd>name of the OCTET STRING field to expand.</dd> 
<dt>const char * objectName</dt> 
<dd>name of the OBJECT IDENTIFIER field to use to define the type for expansion.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Expands an &quot;OCTET STRING&quot; element of a structure created from a DER decoding process (the <b>asn1_der_decoding()</b> function). The type used for expansion is the first one following the definition of the actual value of the OBJECT IDENTIFIER indicated by OBJECTNAME.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if substitution OK, <b>ASN1_ELEMENT_NOT_FOUND</b> if <i>objectName</i> or <i>octetName</i> are not correct, <b>ASN1_VALUE_NOT_VALID</b> if it wasn't possible to find the type to use for expansion, or other errors depending on DER decoding.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
