---

title: "asn1_parser2tree(3)"
name: "asn1_parser2tree"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_parser2tree/"
description: "asn1_parser2tree – API function"
---

<p>asn1_parser2tree – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_parser2tree(const char * file, asn1_node
    * definitions, char * error_desc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * file</dt> 
<dd>specify the path and the name of file that contains ASN.1 declarations.</dd> 
<dt>asn1_node * definitions</dt> 
<dd>return the pointer to the structure created from &quot;file&quot; ASN.1 declarations.</dd> 
<dt>char * error_desc</dt> 
<dd>return the error description or an empty string if success.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Function used to start the parse algorithm. Creates the structures needed to manage the definitions included in <i>file</i> file.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if the file has a correct syntax and every identifier is known, <b>ASN1_ELEMENT_NOT_EMPTY</b> if <i>definitions</i> not <b>NULL</b>, <b>ASN1_FILE_NOT_FOUND</b> if an error occurred while opening <i>file</i> , <b>ASN1_SYNTAX_ERROR</b> if the syntax is not correct, <b>ASN1_IDENTIFIER_NOT_FOUND</b> if in the file there is an identifier that is not defined, <b>ASN1_NAME_TOO_LONG</b> if in the file there is an identifier with more than <b>ASN1_MAX_NAME_SIZE</b> characters.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
