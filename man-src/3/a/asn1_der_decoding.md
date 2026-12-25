---

title: "asn1_der_decoding(3)"
name: "asn1_der_decoding"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_der_decoding/"
description: "asn1_der_decoding – API function"
---

<p>asn1_der_decoding – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_der_decoding(asn1_node * element, const
    void * ider, int ider_len, char *
    errorDescription);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node * element</dt> 
<dd>pointer to an ASN1 structure.</dd> 
<dt>const void * ider</dt> 
<dd>vector that contains the DER encoding.</dd> 
<dt>int ider_len</dt> 
<dd>number of bytes of * <i>ider</i> : <i>ider</i> [0].. <i>ider</i> [len-1].</dd> 
<dt>char * errorDescription</dt> 
<dd>null-terminated string contains details when an error occurred.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Fill the structure * <i>element</i> with values of a DER encoding string. The structure must just be created with function <b>asn1_create_element()</b>.</p>
<p>Note that the * <i>element</i> variable is provided as a pointer for historical reasons.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if DER encoding OK, <b>ASN1_ELEMENT_NOT_FOUND</b> if <i>ELEMENT</i> is <b>NULL</b>, and <b>ASN1_TAG_ERROR</b> or <b>ASN1_DER_ERROR</b> if the der encoding doesn't match the structure name (* <i>ELEMENT</i> deleted).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
