---

title: "asn1_get_object_id_der(3)"
name: "asn1_get_object_id_der"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_get_object_id_der/"
description: "asn1_get_object_id_der – API function"
---

<p>asn1_get_object_id_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_get_object_id_der(const unsigned char *
    der, int der_len, int * ret_len,
    char * str, int str_size);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const unsigned char * der</dt> 
<dd>DER data to decode containing the OBJECT IDENTIFIER</dd> 
<dt>int der_len</dt> 
<dd>Length of DER data to decode.</dd> 
<dt>int * ret_len</dt> 
<dd>Output variable containing the length of the DER data.</dd> 
<dt>char * str</dt> 
<dd>Pre-allocated output buffer to put the textual object id in.</dd> 
<dt>int str_size</dt> 
<dd>Length of pre-allocated output buffer.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Converts a DER encoded object identifier to its textual form. This function expects the DER object identifier without the tag.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> on success, or an error.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
