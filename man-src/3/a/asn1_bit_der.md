---

title: "asn1_bit_der(3)"
name: "asn1_bit_der"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_bit_der/"
description: "asn1_bit_der – API function"
---

<p>asn1_bit_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
void asn1_bit_der(const unsigned char * str, int
    bit_len, unsigned char * der, int *
    der_len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const unsigned char * str</dt> 
<dd>BIT string.</dd> 
<dt>int bit_len</dt> 
<dd>number of meaningful bits in STR.</dd> 
<dt>unsigned char * der</dt> 
<dd>string returned.</dd> 
<dt>int * der_len</dt> 
<dd>number of meaningful bytes of DER (der[0]..der[ans_len-1]).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates a length-value DER encoding for the input data as it would have been for a BIT STRING. The DER encoded data will be copied in <i>der</i> .</p>
<p>Note that the BIT STRING tag is not included in the output.</p>
<p>This function does not return any value because it is expected that <i>der_len</i> will contain enough bytes to store the string plus the DER encoding. The DER encoding size can be obtained using <b>asn1_length_der()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
