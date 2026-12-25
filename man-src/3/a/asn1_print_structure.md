---

title: "asn1_print_structure(3)"
name: "asn1_print_structure"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_print_structure/"
description: "asn1_print_structure – API function"
---

<p>asn1_print_structure – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
void asn1_print_structure(FILE * out,
    asn1_node_const structure, const char * name,
    int mode);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>FILE * out</dt> 
<dd>pointer to the output file (e.g. stdout).</dd> 
<dt>asn1_node_const structure</dt> 
<dd>pointer to the structure that you want to visit.</dd> 
<dt>const char * name</dt> 
<dd>an element of the structure</dd> 
<dt>int mode</dt> 
<dd>specify how much of the structure to print, can be <b>ASN1_PRINT_NAME</b>, <b>ASN1_PRINT_NAME_TYPE</b>, <b>ASN1_PRINT_NAME_TYPE_VALUE</b>, or <b>ASN1_PRINT_ALL</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Prints on the <i>out</i> file descriptor the structure's tree starting from the <i>name</i> element inside the structure <i>structure</i> .</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
