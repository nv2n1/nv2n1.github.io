---

title: "asn1_octet_der(3)"
name: "asn1_octet_der"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_octet_der/"
description: "asn1_octet_der – API function"
---

<p>asn1_octet_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
void asn1_octet_der(const unsigned char * str,
    int str_len, unsigned char * der, int *
    der_len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const unsigned char * str</dt> 
<dd>the input data.</dd> 
<dt>int str_len</dt> 
<dd>STR length (str[0]..str[*str_len-1]).</dd> 
<dt>unsigned char * der</dt> 
<dd>encoded string returned.</dd> 
<dt>int * der_len</dt> 
<dd>number of meaningful bytes of DER (der[0]..der[der_len-1]).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates a length-value DER encoding for the input data. The DER encoding of the input data will be placed in the <i>der</i> variable.</p>
<p>Note that the OCTET STRING tag is not included in the output.</p>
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
