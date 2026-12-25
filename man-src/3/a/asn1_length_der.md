---

title: "asn1_length_der(3)"
name: "asn1_length_der"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_length_der/"
description: "asn1_length_der – API function"
---

<p>asn1_length_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
void asn1_length_der(unsigned long int len,
    unsigned char * der, int * der_len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>unsigned long int len</dt> 
<dd>value to convert.</dd> 
<dt>unsigned char * der</dt> 
<dd>buffer to hold the returned encoding (may be <b>NULL</b>).</dd> 
<dt>int * der_len</dt> 
<dd>number of meaningful bytes of ANS (der[0]..der[der_len-1]).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates the DER encoding of the provided length value. The <i>der</i> buffer must have enough room for the output. The maximum length this function will encode is <b>ASN1_MAX_LENGTH_SIZE</b>.</p>
<p>To know the size of the DER encoding use a <b>NULL</b> value for <i>der</i> .</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
