---

title: "asn1_decode_simple_ber(3)"
name: "asn1_decode_simple_ber"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_decode_simple_ber/"
description: "asn1_decode_simple_ber – API function"
---

<p>asn1_decode_simple_ber – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_decode_simple_ber(unsigned int etype,
    const unsigned char * der, unsigned int
    _der_len, unsigned char ** str, unsigned int *
    str_len, unsigned int * ber_len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>unsigned int etype</dt> 
<dd>The type of the string to be encoded (ASN1_ETYPE_)</dd> 
<dt>const unsigned char * der</dt> 
<dd>the encoded string</dd> 
<dt>unsigned int _der_len</dt> 
<dd>the bytes of the encoded string</dd> 
<dt>unsigned char ** str</dt> 
<dd>a pointer to the data</dd> 
<dt>unsigned int * str_len</dt> 
<dd>the length of the data</dd> 
<dt>unsigned int * ber_len</dt> 
<dd>the total length occupied by BER (may be <b>NULL</b>)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decodes a BER encoded type. The output is an allocated value of the data. This decodes BER STRINGS only. Other types are decoded as DER.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if successful or an error value.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
