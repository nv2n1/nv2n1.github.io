---
title: "mailodf(1)"
name: "mailodf"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mailodf/"
description: "mailodf – Email ODF file as HTML archive"
---

<p>mailodf – Email ODF file as HTML archive</p> <h2>SYNOPSIS</h2>
<pre><code>mailodf [-f from] [-s subject] inputfile recipients...</code></pre><h2>DESCRIPTION</h2>
<p>mailodf is a program that will create a MIME-encapsulated web archive and then sends it as an email. Most email programs that understand HTML understands this format.</p>
<p>“Inputfile” is assumed to be an OpenDocument file of text, spreadsheet or presentation type.</p> <h2>REFERENCES</h2>
<p>HTTRACK (http://www.httrack.com/) can create such archives with the -%M option.</p>
<p>http://en.wikipedia.org/wiki/MHTML</p>
<p>http://www.dsv.su.se/~jpalme/ietf/mhtml.html</p>
<p>http://users.otenet.gr/~geosp/kmhtconvert/</p>
<p>http://www.faqs.org/rfcs/rfc2557.html</p> <h2>EXAMPLE</h2> <pre>mailodf -f lars.oppermann@sun.com -s &quot;F.Y.I&quot; odf-file</pre> <h2>SEE ALSO</h2>
<p>odf2mht</p> <h2>AUTHOR</h2>
<p><b>Søren Roug</b></p>
<p>Original author</p>
