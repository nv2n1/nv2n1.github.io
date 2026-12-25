---

title: "asn1_get_length_der(3)"
name: "asn1_get_length_der"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_get_length_der/"
description: "asn1_get_length_der – API function"
---

<p>asn1_get_length_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
long asn1_get_length_der(const unsigned char *
    der, int der_len, int *
  len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const unsigned char * der</dt> 
<dd>DER data to decode.</dd> 
<dt>int der_len</dt> 
<dd>Length of DER data to decode.</dd> 
<dt>int * len</dt> 
<dd>Output variable containing the length of the DER length field.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extract a length field from DER data.</p> <h2>RETURNS</h2>
<p>Return the decoded length value, or -1 on indefinite length, or -2 when the value was too big to fit in a int, or -4 when the decoded length value plus <i>len</i> would exceed <i>der_len</i> .</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
