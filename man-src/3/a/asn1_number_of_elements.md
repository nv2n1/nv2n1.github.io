---

title: "asn1_number_of_elements(3)"
name: "asn1_number_of_elements"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_number_of_elements/"
description: "asn1_number_of_elements – API function"
---

<p>asn1_number_of_elements – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_number_of_elements(asn1_node_const
    element, const char * name, int *
    num);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node_const element</dt> 
<dd>pointer to the root of an ASN1 structure.</dd> 
<dt>const char * name</dt> 
<dd>the name of a sub-structure of ROOT.</dd> 
<dt>int * num</dt> 
<dd>pointer to an integer where the result will be stored</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Counts the number of elements of a sub-structure called NAME with names equal to &quot;?1&quot;,&quot;?2&quot;, ...</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if successful, <b>ASN1_ELEMENT_NOT_FOUND</b> if <br/> <i>name</i> is not known, <b>ASN1_GENERIC_ERROR</b> if pointer <i>num</i> is <b>NULL</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
