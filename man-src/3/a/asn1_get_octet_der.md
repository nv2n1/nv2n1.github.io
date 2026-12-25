---

title: "asn1_get_octet_der(3)"
name: "asn1_get_octet_der"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_get_octet_der/"
description: "asn1_get_octet_der – API function"
---

<p>asn1_get_octet_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_get_octet_der(const unsigned char * der,
    int der_len, int * ret_len, unsigned char *
    str, int str_size, int *
    str_len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const unsigned char * der</dt> 
<dd>DER data to decode containing the OCTET SEQUENCE.</dd> 
<dt>int der_len</dt> 
<dd>The length of the <i>der</i> data to decode.</dd> 
<dt>int * ret_len</dt> 
<dd>Output variable containing the encoded length of the DER data.</dd> 
<dt>unsigned char * str</dt> 
<dd>Pre-allocated output buffer to put decoded OCTET SEQUENCE in.</dd> 
<dt>int str_size</dt> 
<dd>Length of pre-allocated output buffer.</dd> 
<dt>int * str_len</dt> 
<dd>Output variable containing the length of the contents of the OCTET SEQUENCE.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extract an OCTET SEQUENCE from DER data. Note that this function expects the DER data past the tag field, i.e., the length and content octets.</p> <h2>RETURNS</h2>
<p>Returns <b>ASN1_SUCCESS</b> on success, or an error.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
