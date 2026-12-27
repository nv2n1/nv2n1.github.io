---
title: "asn1_object_id_der(3)"
name: "asn1_object_id_der"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_object_id_der/"
description: "asn1_object_id_der – API function"
---

<p>asn1_object_id_der – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_object_id_der(const char * str, unsigned char * der, int * der_len, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * str</dt> 
<dd>An object identifier in numeric, dot format.</dd> 
<dt>unsigned char * der</dt> 
<dd>buffer to hold the returned encoding (may be <b>NULL</b>).</dd> 
<dt>int * der_len</dt> 
<dd>initially the size of <i>der</i> ; will hold the final size.</dd> 
<dt>unsigned flags</dt> 
<dd>must be zero</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates the DER encoding of the provided object identifier.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if DER encoding was OK, <b>ASN1_VALUE_NOT_VALID</b> if <i>str</i> is not a valid OID, <b>ASN1_MEM_ERROR</b> if the <i>der</i> vector isn't big enough and in this case <i>der_len</i> will contain the length needed.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
