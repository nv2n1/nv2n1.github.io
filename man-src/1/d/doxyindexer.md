---

title: "doxyindexer(1)"
name: "doxyindexer"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doxyindexer/"
description: "doxyindexer – creates a search index from raw search data"
---

<p>doxyindexer – creates a search index from raw search data</p> <h2>SYNOPSIS</h2>
<pre><code>doxyindexer [-o output_dir] searchdata.xml
    [searchdata2.xml...]</code></pre><h2>DESCRIPTION</h2>
<p>Generates a search index called <b>doxysearch.db</b> from one or more search data files produced by Doxygen. Use doxysearch.cgi as a CGI program to search the data indexed by doxyindexer.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> &lt;output_dir&gt;</dt> 
<dd>The directory where doxysearch.db will be written. If omitted, the current directory is used.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doxygen/">doxygen</a>(1), <a href="/docs/linux/man/1-doxysearch/">doxysearch</a>(1), <a href="/docs/linux/man/1-doxywizard/">doxywizard</a>(1).</p>
