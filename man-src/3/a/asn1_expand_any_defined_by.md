---

title: "asn1_expand_any_defined_by(3)"
name: "asn1_expand_any_defined_by"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_expand_any_defined_by/"
description: "asn1_expand_any_defined_by – API function"
---

<p>asn1_expand_any_defined_by – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_expand_any_defined_by(asn1_node_const
    definitions, asn1_node * element);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node_const definitions</dt> 
<dd>ASN1 definitions</dd> 
<dt>asn1_node * element</dt> 
<dd>pointer to an ASN1 structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Expands every &quot;ANY DEFINED BY&quot; element of a structure created from a DER decoding process (asn1_der_decoding function). The element ANY must be defined by an OBJECT IDENTIFIER. The type used to expand the element ANY is the first one following the definition of the actual value of the OBJECT IDENTIFIER.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if Substitution OK, <b>ASN1_ERROR_TYPE_ANY</b> if some &quot;ANY DEFINED BY&quot; element couldn't be expanded due to a problem in OBJECT_ID -&gt; TYPE association, or other error codes depending on DER decoding.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
