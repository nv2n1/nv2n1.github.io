---

title: "asn1_get_tag_der(3)"
name: "asn1_get_tag_der"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_get_tag_der/"
description: "asn1_get_tag_der – API function"
---

<p>asn1_get_tag_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_get_tag_der(const unsigned char * der,
    int der_len, unsigned char * cls, int *
    len, unsigned long * tag);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const unsigned char * der</dt> 
<dd>DER data to decode.</dd> 
<dt>int der_len</dt> 
<dd>Length of DER data to decode.</dd> 
<dt>unsigned char * cls</dt> 
<dd>Output variable containing decoded class.</dd> 
<dt>int * len</dt> 
<dd>Output variable containing the length of the DER TAG data.</dd> 
<dt>unsigned long * tag</dt> 
<dd>Output variable containing the decoded tag (may be <b>NULL</b>).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Decode the class and TAG from DER code.</p> <h2>RETURNS</h2>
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
