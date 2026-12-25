---

title: "asn1_delete_element(3)"
name: "asn1_delete_element"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_delete_element/"
description: "asn1_delete_element – API function"
---

<p>asn1_delete_element – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_delete_element(asn1_node structure,
    const char * element_name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node structure</dt> 
<dd>pointer to the structure that contains the element you want to delete.</dd> 
<dt>const char * element_name</dt> 
<dd>element's name you want to delete.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deletes the element named * <i>element_name</i> inside * <i>structure</i> .</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if successful, <b>ASN1_ELEMENT_NOT_FOUND</b> if the <i>element_name</i> was not found.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
