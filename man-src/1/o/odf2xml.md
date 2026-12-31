---
title: "odf2xml(1)"
name: "odf2xml"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odf2xml/"
description: "odf2xml – Create OpenDocument XML file from OD? package"
---

<p>odf2xml – Create OpenDocument XML file from OD? package</p> <h2>SYNOPSIS</h2>
<pre><code>odf2xml [-e] [-o outputfile] [inputfile]</code></pre><h2>DESCRIPTION</h2>
<p>OpenDocument can be a complete office document in a single XML file. The script will take an OpenDocument and create an XML file This is mainly useful XML processors such as XSL transformation.</p>
<p>&quot;Inputfile&quot; is assumed to be an OpenDocument file. If there is no inputfile, the program will read from standard input.</p> <h2>OPTIONS</h2>
<p>-e</p>
<p>Normally, images that are stored in the archive in the Pictures folder are ignored. Using the -e flag will <i>embed</i> the images in the XML as base64.</p>
<p>-o <i>outputfile</i></p>
<p>If output file is not specified output will be to standard out.</p> <h2>EXAMPLE</h2> <pre>odf2xml -o file.xml  testdocument.odt</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xml2odf/">xml2odf</a></b>(1)</p> <h2>BUGS</h2>
<p>Doesn't handle external data -- images and such.</p> <h2>AUTHOR</h2>
<p><b>Søren Roug</b></p>
<p>Original author</p>
