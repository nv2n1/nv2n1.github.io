---

title: "asn1_der_coding(3)"
name: "asn1_der_coding"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_der_coding/"
description: "asn1_der_coding – API function"
---

<p>asn1_der_coding – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_der_coding(asn1_node_const element,
    const char * name, void * ider, int *
    len, char * ErrorDescription);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node_const element</dt> 
<dd>pointer to an ASN1 element</dd> 
<dt>const char * name</dt> 
<dd>the name of the structure you want to encode (it must be inside *POINTER).</dd> 
<dt>void * ider</dt> 
<dd>vector that will contain the DER encoding. DER must be a pointer to memory cells already allocated.</dd> 
<dt>int * len</dt> 
<dd>number of bytes of * <i>ider</i> : <i>ider</i> [0].. <i>ider</i> [len-1], Initially holds the sizeof of der vector.</dd> 
<dt>char * ErrorDescription</dt> 
<dd>return the error description or an empty string if success.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates the DER encoding for the NAME structure (inside *POINTER structure).</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if DER encoding OK, <b>ASN1_ELEMENT_NOT_FOUND</b> if <i>name</i> is not a valid element, <b>ASN1_VALUE_NOT_FOUND</b> if there is an element without a value, <b>ASN1_MEM_ERROR</b> if the <i>ider</i> vector isn't big enough and in this case <i>len</i> will contain the length needed.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
