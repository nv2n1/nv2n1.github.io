---
title: "asn1_der_decoding_startend(3)"
name: "asn1_der_decoding_startend"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_der_decoding_startend/"
description: "asn1_der_decoding_startend – API function"
---

<p>asn1_der_decoding_startEnd – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_der_decoding_startEnd(asn1_node element,
    const void * ider, int ider_len, const char *
    name_element, int * start, int *
    end);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node element</dt> 
<dd>pointer to an ASN1 element</dd> 
<dt>const void * ider</dt> 
<dd>vector that contains the DER encoding.</dd> 
<dt>int ider_len</dt> 
<dd>number of bytes of * <i>ider</i> : <i>ider</i> [0].. <i>ider</i> [len-1]</dd> 
<dt>const char * name_element</dt> 
<dd>an element of NAME structure.</dd> 
<dt>int * start</dt> 
<dd>the position of the first byte of NAME_ELEMENT decoding ( <i>ider</i> [*start])</dd> 
<dt>int * end</dt> 
<dd>the position of the last byte of NAME_ELEMENT decoding ( <i>ider</i> [*end])</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Find the start and end point of an element in a DER encoding string. I mean that if you have a der encoding and you have already used the function <b>asn1_der_decoding()</b> to fill a structure, it may happen that you want to find the piece of string concerning an element of the structure.</p>
<p>One example is the sequence &quot;tbsCertificate&quot; inside an X509 certificate.</p>
<p>Note that since libtasn1 3.7 the <i>ider</i> and <i>ider_len</i> parameters can be omitted, if the element is already decoded using <b>asn1_der_decoding()</b>.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if DER encoding OK, <b>ASN1_ELEMENT_NOT_FOUND</b> if ELEMENT is <b>asn1_node</b> EMPTY or <i>name_element</i> is not a valid element, <b>ASN1_TAG_ERROR</b> or <b>ASN1_DER_ERROR</b> if the der encoding doesn't match the structure ELEMENT.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
