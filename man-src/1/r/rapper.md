---

title: "rapper(1)"
name: "rapper"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rapper/"
description: "rapper – Raptor RDF parsing and serializing utility"
---

<p>rapper – Raptor RDF parsing and serializing utility</p> <h2>SYNOPSIS</h2>
<pre><code>rapper [OPTIONS] INPUT-URI [INPUT-BASE-URI]</code></pre><h2>EXAMPLE</h2>
<pre><b>rapper -o ntriples http://planetrdf.com/guide/rss.rdf</b>
<b>rapper -i rss-tag-soup -o rss-1.0 pile-of-rss.xml http://example.org/base/</b>
<b>rapper --count http://example.org/index.rdf</b></pre> <h2>DESCRIPTION</h2>
<p>The <b>rapper</b> utility allows parsing of RDF content by the <b>Raptor</b> RDF parser toolkit emitting the results as RDF triples in a choice of syntaxes. The <i>INPUT-URI</i> can be a file name, '-' for standard input or if Raptor is built with a WWW retrieval library, a general URI. The optional <i>INPUT-BASE-URI</i> is used as the document parser base URI if present otherwise defaults to the <i>INPUT-URI</i>. A value of '-' means no base URI.</p> <h2>OPTIONS</h2>
<p>rapper uses the usual GNU command line syntax, with long options starting with two dashes (`-') if supported by the getopt_long function. Otherwise the short options are only available.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a summary of the options.</dd> 
<dt><b>-i, --input FORMAT</b></dt> 
<dd>Set the input <i>FORMAT</i> to one of 'rdfxml' (RDF/XML, default), 'ntriples' (N-Triples, see below), 'turtle' (Turtle, see below) or 'rss-tag-soup' (RSS Tag Soup). The RSS Tag Soup parser can turn the many XML RSS formats, Atom 0.3 and Atom 1.0 into RDF triples.</dd>
<dd>The list of parsers depends on how <a href="/docs/linux/man/3-libraptor/">libraptor</a>(3) was built. The list of supported parsers is given in the help summary given by -h.</dd></dl>
<dl> 
<dt><b>-I, --input-uri URI</b></dt> 
<dd>Set the input/parser base <i>URI</i> or use value '-' for no base. The default is the INPUT-URI argument value.</dd> 
<dt><b>-o, --output FORMAT</b></dt> 
<dd>Set the output <i>FORMAT</i> to 'ntriples' (N-Triples, default), 'rdfxml' (RDF/XML), 'rdfxml-abbrev' (RDF/XML with abbreviations) or 'rss-1.0' (RSS 1.0, also an RDF/XML syntax).</dd>
<dd>The list of serializers depends on how <a href="/docs/linux/man/3-libraptor/">libraptor</a>(3) was built. The list of supported serializers is given in the help summary given by -h.</dd></dl>
<dl> 
<dt><b>-O, --output-uri URI</b></dt> 
<dd>Set the output/serializer base <i>URI</i> or use value '-' for no base. The default is the input base uri, either set by the argument INPUT-BASE-URI or via options <b>-I, --input-uri URI</b></dd> 
<dt><b>-c, --count</b></dt> 
<dd>Only count the triples and produce no other output.</dd> 
<dt><b>-e, --ignore-errors</b></dt> 
<dd>Ignore errors, do not emit the messages and try to continue parsing.</dd> 
<dt><b>-f, --feature FEATURE[=VALUE]</b></dt> 
<dd>Set a parser or serializer feature <i>FEATURE</i> to a value, or to 1 if <i>VALUE</i> is omitted, Use -f help to get lists of valid parser and serializer features.</dd>
<dd>If the form -f 'xmlns:<i>prefix</i>=&quot;<i>uri</i>&quot;' is used, the prefix and namespace uri given will be set for serializing. The syntax matches XML in that either or both of <i>prefix</i> or <i>uri</i> can be omitted.</dd></dl>
<dl> 
<dt><b>-g, --guess</b></dt> 
<dd>Guess the parser to use from the source-URI rather than use the -i FORMAT.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>No extra information messages.</dd> 
<dt><b>-r, --replace-newlines</b></dt> 
<dd>Replace newlines in multi-line literals with spaces.</dd> 
<dt><b>--show-graphs</b></dt> 
<dd>Print graph names (URIs) as they are seen in the input. This only has a meaning for parsers that support graph names such as the TRiG parser.</dd> 
<dt><b>--show-namespaces</b></dt> 
<dd>Print namespaces as they are seen in the input.</dd> 
<dt><b>-t, --trace</b></dt> 
<dd>Print URIs retrieved during parsing. Especially useful for monitoring what the guess and GRDDL parsers are doing.</dd> 
<dt><b>-w, --ignore-warnings</b></dt> 
<dd>Ignore warnings, do not emit the messages.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print the raptor version and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>rapper -q -i ntriples -o rdfxml -f 'xmlns:rss=&quot;http://purl.org/rss/1.0/&quot;' -f 'xmlns:ex=&quot;http://example.org/&quot;' tests/test.nt</b> <br/> <b>rapper -q -o rdfxml -f 'xmlns:rdfs=&quot;http://www.w3.org/2000/01/rdf-schema#&quot;' tests/rdf-schema.rdf 'http://www.w3.org/2000/01/rdf-schema#'</b></p> <h2>CONFORMING TO</h2>
<p><i>RDF/XML Syntax (Revised)</i>, W3C Recommendation, <a href="http://www.w3.org/TR/rdf-syntax-grammar/">http://www.w3.org/TR/rdf-syntax-grammar/</a></p>
<p><i>N-Triples</i>, in <i>RDF Test Cases</i>, Jan Grant and Dave Beckett (eds.), W3C Recommendation, <a href="http://www.w3.org/TR/rdf-testcases/#ntriples">http://www.w3.org/TR/rdf-testcases/#ntriples</a></p>
<p><i>Turtle Terse RDF Triple Language</i>, Dave Beckett, <a href="http://www.dajobe.org/2004/01/turtle/">http://www.dajobe.org/2004/01/turtle/</a></p>
<p><i>RDFA in XHTML: Syntax and Processing</i>, Ben Adida, Mark Birbeck, Shane McCarron and Steven Pemberton (eds.), W3C Candidate Recommendation, 20 June 2008 <a href="http://www.w3.org/TR/2008/CR-rdfa-syntax-20080620/">http://www.w3.org/TR/2008/CR-rdfa-syntax-20080620/</a></p>
<p><i>RDF Site Summary (RSS) 1.0</i>, 2000-12-06 <a href="http://purl.org/rss/1.0/spec">http://purl.org/rss/1.0/spec</a></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libraptor/">libraptor</a>(3),</b><a href="/docs/linux/man/1-raptor-config/">raptor-config</a>(1)</p> <h2>CHANGES</h2> <h3>2.0.0</h3>
<p>Removed -a option that did nothing.</p>
<p>Removed -m option from rapper but it was never documented here.</p>
<p>Removed -n option that was long hidden.</p>
<p>Removed -s option that was equivalent to -f scanForRDF</p> <h3>1.4.16</h3>
<p>Added -I/--input-uri and -O/--output-uri to set the input and output (parser and serializer) base URIs separately.</p> <h3>1.4.15</h3>
<p>Added -t/--trace to do URI traces.</p> <h3>1.4.5</h3>
<p>Updated to add serializer rdfxml-abbrev</p> <h3>1.4.3</h3>
<p>Updated potential parser and serializers and described -f for defining namespaces.</p> <h3>1.3.0</h3>
<p>Added -f for features. <br/> Added -g for guessing the parser to use.</p> <h3>1.1.0</h3>
<p>Removed -a, --assume since rdf:RDF is now always optional.</p> <h2>AUTHOR</h2>
<p>Dave Beckett - <a href="http://www.dajobe.org/">http://www.dajobe.org/</a></p>
