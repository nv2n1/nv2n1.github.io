---

title: "xmltoman(1)"
name: "xmltoman"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmltoman/"
description: "xmltoman – xml to man converter"
---

<p>xmltoman – xml to man converter</p> <h2>SYNOPSIS</h2>
<pre><code>xmltoman file.1.xml &gt; file.1</code></pre><h2>DESCRIPTION</h2>
<p>xmltoman is a small script to convert XML to a MAN page in GROFF format. It features the usual man page items such a description, options, see also etc. The XML format also supports converting to HTML pages.</p>
<p>You will find the DTD in <i>/usr/share/xmltoman/</i> on a Debian GNU/Linux system. There is also an XSL file to generate html using <b><a href="/docs/linux/man/1-xsltproc/">xsltproc</a>(1)</b>.</p> <h2>FILES</h2>
<p><i>/usr/share/xmltoman/xmltoman.dtd</i> the DTD file.</p>
<p><i>/usr/share/xmltoman/xmltoman.xsl</i> XSLT stylesheet to generate HTML.</p>
<p><i>/usr/share/xmltoman/xmltoman.css</i> stylesheet to be used for HTML.</p> <h2>AUTHOR</h2>
<p>xmltoman was written by Oliver Kurth &lt;oku@masqmail.cx&gt;</p> <h2>MAINTAINER</h2>
<p>xmltoman is currently maintained by Adam Bilbrough</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xmlmantohtml/">xmlmantohtml</a>(1)</b></p> <h2>COMMENTS</h2>
<p>This man page was written using <b><a href="/docs/linux/man/1-xmltoman/">xmltoman</a>(1)</b> by the same author and / or maintainer.</p>
