---

title: "asn1_create_element(3)"
name: "asn1_create_element"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_create_element/"
description: "asn1_create_element – API function"
---

<p>asn1_create_element – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_create_element(asn1_node_const
    definitions, const char * source_name, asn1_node
    * element);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node_const definitions</dt> 
<dd>pointer to the structure returned by &quot;parser_asn1&quot; function</dd> 
<dt>const char * source_name</dt> 
<dd>the name of the type of the new structure (must be inside p_structure).</dd> 
<dt>asn1_node * element</dt> 
<dd>pointer to the structure created.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates a structure of type <i>source_name</i> . Example using &quot;pkix.asn&quot;:</p>
<p>rc = asn1_create_element(cert_def, &quot;PKIX1.Certificate&quot;, certptr);</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if creation OK, <b>ASN1_ELEMENT_NOT_FOUND</b> if <br/> <i>source_name</i> is not known.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
