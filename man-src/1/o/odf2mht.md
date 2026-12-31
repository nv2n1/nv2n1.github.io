---
title: "odf2mht(1)"
name: "odf2mht"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odf2mht/"
description: "odf2mht – Convert ODF to HTML archive"
---

<p>odf2mht – Convert ODF to HTML archive</p> <h2>SYNOPSIS</h2>
<pre><code>odf2mht path</code></pre><h2>DESCRIPTION</h2>
<p><b>Odf2mht</b> is a program that will create a MIME-encapsulated web archive (.mht) format where images are preserved. The file can be read by Internet Explorer, MS-Word and many email programs such as MS-Outlook. It will write the web archive to stdout.</p>
<p>“Path” is assumed to be an OpenDocument file of text, spreadsheet or presentation type.</p> <h2>REFERENCES</h2>
<p>HTTRACK (http://www.httrack.com/) can create such archives with the -%M option.</p>
<p>http://en.wikipedia.org/wiki/MHTML</p>
<p>http://www.dsv.su.se/~jpalme/ietf/mhtml.html</p>
<p>http://users.otenet.gr/~geosp/kmhtconvert/</p>
<p>http://www.faqs.org/rfcs/rfc2557.html</p> <h2>EXAMPLE</h2> <pre>odf2mht example.odt &gt;example.mht</pre> <h2>BUGS</h2>
<p>IE6 seems to have problems with large MHT files.</p> <h2>SEE ALSO</h2>
<p><b>odftools</b>(1), <b>odf2war</b>(1), <b><a href="/docs/linux/man/1-mailodf/">mailodf</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Søren Roug</b></p>
<p>Original author</p>
