---

title: "asn1_copy_node(3)"
name: "asn1_copy_node"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_copy_node/"
description: "asn1_copy_node – API function"
---

<p>asn1_copy_node – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_copy_node(asn1_node dst, const char *
    dst_name, asn1_node_const src, const char *
    src_name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node dst</dt> 
<dd>Destination asn1 node.</dd> 
<dt>const char * dst_name</dt> 
<dd>Field name in destination node.</dd> 
<dt>asn1_node_const src</dt> 
<dd>Source asn1 node.</dd> 
<dt>const char * src_name</dt> 
<dd>Field name in source node.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create a deep copy of a asn1_node variable. That function requires <i>dst</i> to be expanded using <b>asn1_create_element()</b>.</p> <h2>RETURNS</h2>
<p>Return <b>ASN1_SUCCESS</b> on success.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
