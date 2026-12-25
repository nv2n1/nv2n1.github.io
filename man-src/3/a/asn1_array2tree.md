---

title: "asn1_array2tree(3)"
name: "asn1_array2tree"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_array2tree/"
description: "asn1_array2tree – API function"
---

<p>asn1_array2tree – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_array2tree(const asn1_static_node *
    array, asn1_node * definitions, char *
    errorDescription);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const asn1_static_node * array</dt> 
<dd>specify the array that contains ASN.1 declarations</dd> 
<dt>asn1_node * definitions</dt> 
<dd>return the pointer to the structure created by *ARRAY ASN.1 declarations</dd> 
<dt>char * errorDescription</dt> 
<dd>return the error description.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates the structures needed to manage the ASN.1 definitions. <br/> <i>array</i> is a vector created by <b>asn1_parser2array()</b>.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if structure was created correctly, <b>ASN1_ELEMENT_NOT_EMPTY</b> if * <i>definitions</i> not NULL, <b>ASN1_IDENTIFIER_NOT_FOUND</b> if in the file there is an identifier that is not defined (see <i>errorDescription</i> for more information), <b>ASN1_ARRAY_ERROR</b> if the array pointed by <i>array</i> is wrong.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
