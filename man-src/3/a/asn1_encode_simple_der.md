---

title: "asn1_encode_simple_der(3)"
name: "asn1_encode_simple_der"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_encode_simple_der/"
description: "asn1_encode_simple_der – API function"
---

<p>asn1_encode_simple_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_encode_simple_der(unsigned int etype,
    const unsigned char * str, unsigned int str_len,
    unsigned char * tl, unsigned int *
  tl_len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>unsigned int etype</dt> 
<dd>The type of the string to be encoded (ASN1_ETYPE_)</dd> 
<dt>const unsigned char * str</dt> 
<dd>the string data.</dd> 
<dt>unsigned int str_len</dt> 
<dd>the string length</dd> 
<dt>unsigned char * tl</dt> 
<dd>the encoded tag and length</dd> 
<dt>unsigned int * tl_len</dt> 
<dd>the bytes of the <i>tl</i> field</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates the DER encoding for various simple ASN.1 types like strings etc. It stores the tag and length in <i>tl</i> , which should have space for at least <b>ASN1_MAX_TL_SIZE</b> bytes. Initially <i>tl_len</i> should contain the size of <i>tl</i> .</p>
<p>The complete DER encoding should consist of the value in <i>tl</i> appended with the provided <i>str</i> .</p> <h2>RETURNS</h2>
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
