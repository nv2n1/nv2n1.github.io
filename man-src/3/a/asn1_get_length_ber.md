---

title: "asn1_get_length_ber(3)"
name: "asn1_get_length_ber"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_get_length_ber/"
description: "asn1_get_length_ber – API function"
---

<p>asn1_get_length_ber – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
long asn1_get_length_ber(const unsigned char *
    ber, int ber_len, int *
  len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const unsigned char * ber</dt> 
<dd>BER data to decode.</dd> 
<dt>int ber_len</dt> 
<dd>Length of BER data to decode.</dd> 
<dt>int * len</dt> 
<dd>Output variable containing the length of the BER length field.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Extract a length field from BER data. The difference to <b>asn1_get_length_der()</b> is that this function will return a length even if the value has indefinite encoding.</p> <h2>RETURNS</h2>
<p>Return the decoded length value, or negative value when the value was too big.</p> <h2>SINCE</h2>
<p>2.0</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
