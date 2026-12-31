---

title: "flickrdf(1)"
name: "flickrdf"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flickrdf/"
description: "flickrdf – call Flickr API"
---

<p>flickrdf – call Flickr API</p> <h2>SYNOPSIS</h2>
<pre><code>flickrdf [-d DELAY] [-a FROB] [-h] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>flickrdf</b> is a utility that uses the <i>photos.getInfo</i> API to interpret the description fields and the tags for a photo URI into RDF triples. If raptor is present, it will be used to provide proper serializing to RDF rather than the built in and hacky ntriples/turtle output.</p>
<p>Machine tags when they are found are scanned for <i>xmlns:prefix=uri</i> and then all other machine tags with that prefix turn into triples. Several prefixes are also pre-defined by the library to automatically get turned into triples without an xmlns, such as <i>blue:</i>, <i>cell:</i>, <i>filter:</i> and <i>geo:</i>. Non-machine tags are not yet interpreted.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display the version of the program and exit.</dd> 
<dt><b>-d <i>DELAY</i>, --delay <i>DELAY</i></b></dt> 
<dd>Set delay between requests to <i>DELAY</i> milliseconds.</dd> 
<dt><b>-D, --debug</b></dt> 
<dd>Print lots of debugging output.</dd> 
<dt><b>-o, --output <i>FORMAT</i></b></dt> 
<dd>Set output format to <i>FORMAT</i>. <i>FORMAT</i> is one of: <br/> <i>ntriples</i> N-Triples (default) <br/> <i>turtle</i> Turtle <br/> <i>rdfxml</i>-xmp RDF/XML (XMP Profile) <br/> <i>rdfxml</i>-abbrev RDF/XML (Abbreviated) <br/> <i>rdfxml</i> RDF/XML <br/> <i>rss-1.0</i> RSS 1.0 <br/> <i>dot</i> GraphViz DOT format The exact list depends on the version of Raptor that flickcurl is linked against.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flickcurl/">flickcurl</a>(1),</b><a href="/docs/linux/man/3-libraptor/">libraptor</a>(3).</p> <h2>AUTHOR</h2>
<p>flickrdf was written by David Beckett.</p>
<p>This manual page was written by Kumar Appaiah &lt;akumar@ee.iitm.ac.in&gt;, for the Debian project (but may be used by others).</p>
