---

title: "asn1_parser2array(3)"
name: "asn1_parser2array"
section: "3"
letter: "a"
url: "/docs/linux/man/3-asn1_parser2array/"
description: "asn1_parser2array – API function"
---

<p>asn1_parser2array – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libtasn1.h&gt;
int asn1_parser2array(const char * inputFileName,
    const char * outputFileName, const char *
    vectorName, char * error_desc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char * inputFileName</dt> 
<dd>specify the path and the name of file that contains ASN.1 declarations.</dd> 
<dt>const char * outputFileName</dt> 
<dd>specify the path and the name of file that will contain the C vector definition.</dd> 
<dt>const char * vectorName</dt> 
<dd>specify the name of the C vector.</dd> 
<dt>char * error_desc</dt> 
<dd>return the error description or an empty string if success.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Function that generates a C structure from an ASN1 file. Creates a file containing a C vector to use to manage the definitions included in <i>inputFileName</i> file. If <i>inputFileName</i> is &quot;/aa/bb/xx.yy&quot; and <i>outputFileName</i> is <b>NULL</b>, the file created is &quot;/aa/bb/xx_asn1_tab.c&quot;. If <i>vectorName</i> is <b>NULL</b> the vector name will be &quot;xx_asn1_tab&quot;.</p> <h2>RETURNS</h2>
<p><b>ASN1_SUCCESS</b> if the file has a correct syntax and every identifier is known, <b>ASN1_FILE_NOT_FOUND</b> if an error occurred while opening <i>inputFileName</i> , <b>ASN1_SYNTAX_ERROR</b> if the syntax is not correct, <b>ASN1_IDENTIFIER_NOT_FOUND</b> if in the file there is an identifier that is not defined, <b>ASN1_NAME_TOO_LONG</b> if in the file there is an identifier with more than <b>ASN1_MAX_NAME_SIZE</b> characters.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2025 Free Software Foundation, Inc.. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>libtasn1</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>libtasn1</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info libtasn1</b></dd>
</dl>
<p>should give you access to the complete manual. As an alternative you may obtain the manual from:</p>
<dl> 
 
<dd><b>https://www.gnu.org/software/libtasn1/manual/</b></dd>
</dl>
