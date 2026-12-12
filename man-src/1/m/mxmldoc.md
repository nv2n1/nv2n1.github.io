---

title: "mxmldoc(1)"
name: "mxmldoc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mxmldoc/"
description: "mxmldoc – mini-xml documentation generator"
---

<p> mxmldoc &#8211; mini-xml documentation generator</p>
<h2>SYNOPSIS</h2>
<p> <code>mxmldoc</code> --no-output [ <i>filename.xml</i> ] <i>source file(s)</i> ]<br/>
 <code>mxmldoc</code> [ --footer <i>footerfile</i> ] [ --header <i>headerfile</i> ] [ --intro <i>introfile</i> ] [ --section <i>section</i> ] [ --title <i>title</i> ] [ <i>filename.xml</i> ] [ <i>source file(s)</i> ] &gt; <i>filename.html</i><br/>
 <code>mxmldoc</code> --docset <i>directory.docset</i> [ --docversion <i>version</i> ] [ --feedname <i>name</i> ] [ --feedurl <i>url</i> ] [ --footer <i>footerfile</i> ] [ --header <i>headerfile</i> ] [ --intro <i>introfile</i> ] [ --section <i>section</i> ] [ --title <i>title</i> ] [ <i>filename.xml</i> ] [ <i>source file(s)</i> ]<br/>
 <code>mxmldoc</code> --tokens <i>path</i> [ <i>filename.xml</i> ] [ <i>source file(s)</i> ] &gt; tokens.xml<br/>
 <code>mxmldoc</code> --framed <i>basename</i> [ --footer <i>footerfile</i> ] [ --header <i>headerfile</i> ] [ --intro <i>introfile</i> ] [ --section <i>section</i> ] [ --title <i>title</i> ] [ <i>filename.xml</i> ] [ <i>source file(s)</i> ]<br/>
 <code>mxmldoc</code> [ --footer <i>footerfile</i> ] [ --header <i>headerfile</i> ] [ --intro <i>introfile</i> ] --man <i>manpage</i> [ --section <i>section</i> ] [ --title <i>title</i> ] [ <i>filename.xml</i> ] [ <i>source file(s)</i> ] &gt; <i>filename.man</i></p>
<h2>DESCRIPTION</h2>
<p> <i>mxmldoc</i> scans the specified C and C++ source files to produce an XML representation of globally accessible classes, constants, enumerations, functions, structures, typedefs, unions, and variables &#8211; the XML file is updated as necessary. By default, a HTML representation of the XML file is written to the standard output. Use the <i>--no-output</i> option to disable the HTML output. </p>
<p> Man page source can be generated using the <i>--man</i> option. </p>
<p> If no source files are specified then the current XML file is converted to the standard output. </p>
<p> In general, any C or C++ source code is handled by <i>mxmldoc</i>, however it was specifically written to handle code with documentation that is formatted according to the CUPS Developer Guide which is available at &quot;<a rel="nofollow" href="http://www.cups.org/documentation.php">http://www.cups.org/documentation.php</a>&quot;.</p>
<h2>OPTIONS</h2>
<dl>
<dt>--docset directory.docset</dt>
<dd>
 Creates an Xcode documentation set in the specified directory.</dd>
<dt>--docversion version</dt>
<dd>
 Specifies the version number for the Xcode documentation set.</dd>
<dt>--feedname name</dt>
<dd>
 Specifies the Xcode documentation set feed name, typically the project or company name.</dd>
<dt>--feedurl url</dt>
<dd>
 Specifies the Xcode documentation set feed URL which must point to an ATOM file linking to updates.</dd>
<dt>--footer footerfile</dt>
<dd>
 Inserts the specified file at the bottom of the output documentation.</dd>
<dt>--framed basename</dt>
<dd>
 Creates HTML documentation using frames &#8211; one for the table-of-contents and one for the body.</dd>
<dt>--header headerfile</dt>
<dd>
 Inserts the specified file at the top of the output documentation.</dd>
<dt>--intro introfile</dt>
<dd>
 Inserts the specified file before the table of contents.</dd>
<dt>--man manpage</dt>
<dd>
 Generated a man page instead of HTML documentation.</dd>
<dt>--no-output</dt>
<dd>
 Disables generation of documentation on the standard output.</dd>
<dt>--section section</dt>
<dd>
 Sets the section/keywords in the output documentation.</dd>
<dt>--title title</dt>
<dd>
 Sets the title of the output documentation.</dd>
<dt>--tokens</dt>
<dd>
 Generates a Tokens.xml file for use with the Xcode documentation tools.</dd></dl>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/3-mxml/">mxml</a>(3), Mini-XML Programmers Manual, <a rel="nofollow" href="http://www.minixml.org/">http://www.minixml.org/</a></p>
<h2>COPYRIGHT</h2>
<p> Copyright 2003-2009 by Michael Sweet. </p>
