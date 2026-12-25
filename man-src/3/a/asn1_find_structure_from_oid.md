---

title: "asn1_find_structure_from_oid(3)"
name: "asn1_find_structure_from_oid"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_find_structure_from_oid/"
description: "asn1_find_structure_from_oid – API function"
---

<p>asn1_find_structure_from_oid – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
const char * asn1_find_structure_from_oid(asn1_node_const
    definitions, const char * oidValue);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>asn1_node_const definitions</dt> 
<dd>ASN1 definitions</dd> 
<dt>const char * oidValue</dt> 
<dd>value of the OID to search (e.g. &quot;1.2.3.4&quot;).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Search the structure that is defined just after an OID definition.</p> <h2>RETURNS</h2>
<p><b>NULL</b> when <i>oidValue</i> not found, otherwise the pointer to a constant string that contains the element name defined just after the OID.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
