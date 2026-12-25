---

title: "asn1_der_decoding_element(3)"
name: "asn1_der_decoding_element"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_der_decoding_element/"
description: "asn1_der_decoding_element – API function"
---

<p>asn1_der_decoding_element – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_der_decoding_element(asn1_node *
    structure, const char * elementName, const void
    * ider, int len, char *
    errorDescription);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node * structure</dt> 
<dd>pointer to an ASN1 structure</dd> 
<dt>const char * elementName</dt> 
<dd>name of the element to fill</dd> 
<dt>const void * ider</dt> 
<dd>vector that contains the DER encoding of the whole structure.</dd> 
<dt>int len</dt> 
<dd>number of bytes of *der: der[0]..der[len-1]</dd> 
<dt>char * errorDescription</dt> 
<dd>null-terminated string contains details when an error occurred.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Fill the element named <i>ELEMENTNAME</i> with values of a DER encoding string. The structure must just be created with function <b>asn1_create_element()</b>. The DER vector must contain the encoding string of the whole <i>STRUCTURE</i> . If an error occurs during the decoding procedure, the * <i>STRUCTURE</i> is deleted and set equal to <b>NULL</b>.</p>
<p>This function is deprecated and may just be an alias to asn1_der_decoding in future versions. Use <b>asn1_der_decoding()</b> instead.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if DER encoding OK, <b>ASN1_ELEMENT_NOT_FOUND</b> if ELEMENT is <b>NULL</b> or <i>elementName</i> == NULL, and <b>ASN1_TAG_ERROR</b> or <b>ASN1_DER_ERROR</b> if the der encoding doesn't match the structure <i>structure</i> (*ELEMENT deleted).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
