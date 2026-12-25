---

title: "asn1_find_node(3)"
name: "asn1_find_node"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_find_node/"
description: "asn1_find_node – API function"
---

<p>asn1_find_node – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
asn1_node asn1_find_node(asn1_node_const pointer,
    const char * name);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node_const pointer</dt> 
<dd>NODE_ASN element pointer.</dd> 
<dt>const char * name</dt> 
<dd>null terminated string with the element's name to find.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Searches for an element called <i>name</i> starting from <i>pointer</i> . The name is composed by different identifiers separated by dots. When * <i>pointer</i> has a name, the first identifier must be the name of * <i>pointer</i> , otherwise it must be the name of one child of * <i>pointer</i> .</p> <h2>RETURNS</h2>
<p>the search result, or <b>NULL</b> if not found.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
