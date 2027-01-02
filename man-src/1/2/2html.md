---
title: "2html(1)"
name: "2html"
section: "1"
letter: "2"
url: "/docs/linux/man/1-2html/"
description: "xml2 – convert xml documents in a flat format"
---

<p>xml2 – convert xml documents in a flat format</p>
<p>2xml - convert flat format into xml</p>
<p>html2 - convert html documents in a flat format</p>
<p>2html - convert flat format into html</p>
<p>csv2 - convert csv files in a flat format</p>
<p>2csv - convert flat format into csv</p> <h2>SYNOPSIS</h2>
<pre><code>&lt;xml2|2xml|html2|2html|csv2|2csv&gt; &gt; outfile &lt; infile</code></pre><h2>DESCRIPTION</h2>
<p>There are six tools. Except csv2 and and 2csv they don't take any command-line arguments. They are all simple filters which can be used to read files from standard input in one format and output it to standard output in another format.</p>
<p>The flat format used by the tools is specific to these tools. It is a syntax for representing structured markup in a way that makes it easy to process with line-oriented tools. The same format is used for HTML and XML; in fact, you can think of html2 as converting HTML to XHTML and running xml2 on the result; likewise 2html and 2xml. (Of course, this isn't how the implementation works.)</p> <h2>SEE ALSO</h2>
<p>This program does normally not include any documentation in form of manpages. However it has a real excellent documentation online with a lot of example. In fact this manpage was based on this documentation.</p>
<p>Please find it on:</p>
<p>http://dan.egnor.name/xml2/ref</p>
<p>Examples can be found here:</p>
<p>http://dan.egnor.name/xml2/examples</p> <h2>AUTHOR</h2>
<p>xml2 was written by Dan Egnor.</p>
<p>This manpage was written by Patrick Schoenfeld &lt;schoenfeld@in-medias-res.com&gt; for the Debian project, but may be used by others under the same terms as xml2 is distributed.</p> <h2>BUGS</h2>
<p>Bugs can be reported through the Debian Bug tracking system.</p>
