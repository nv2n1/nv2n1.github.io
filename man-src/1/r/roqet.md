---

title: "roqet(1)"
name: "roqet"
section: "1"
letter: "r"
url: "/docs/linux/man/1-roqet/"
description: "roqet – Rasqal RDF query utility"
---

<p>roqet – Rasqal RDF query utility</p> <h2>SYNOPSIS</h2>
<pre><code>roqet [OPTIONS] &lt;query-URI&gt; [base-URI]
roqet [OPTIONS]-e query-string [base-URI]
roqet [OPTIONS]-p sparql-protocol-service-URI query-URI [base-URI]
roqet [OPTIONS]-p sparql-protocol-service-URI [-e query-string ] [base-URI]
roqet [OPTIONS]-t query results file [base-URI]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>roqet</b> utility allows querying of RDF content using the <b>Rasqal</b> RDF query library, printing the results for variable bindings, RDF graph or boolean results in a variety of formats. The query is read from <i>query-URI</i> and the optional <i>base-URI</i> is used as the base URI of the query if present.</p> <h2>MAIN OPTIONS</h2>
<p>roqet uses the usual GNU command line syntax, with long options starting with two dashes (`-') if supported by the getopt_long function. Otherwise only the short options are available.</p>
<dl> 
<dt><b>-e, --exec QUERY</b></dt> 
<dd>Execute the query string in the argument <i>QUERY</i> instead of reading the query from a URI (when <b>-e</b> / <b>--exec</b> is not given).</dd> 
<dt><b>-i, --input LANGUAGE</b></dt> 
<dd>Set the input query <i>LANGUAGE</i> to one of the supported languages which includes 'sparql' (SPARQL Query Language for RDF, default), 'sparql11' and 'laqrs'. The full list of supported languages and subsets is given in the help summary with the <b>-h</b> / <b>--help</b> option.</dd> 
<dt><b>-p, --protocol SERVICE-URI</b></dt> 
<dd>Call the SPARQL HTTP protocol <i>SERVICE-URI</i> to execute the query instead of executing it inside the Rasqal query engine locally ( when <b>-e</b> is given, or a query string given)</dd> 
<dt><b>-r, --results FORMAT</b></dt> 
<dd>Set the query results output <i>FORMAT</i></dd>
<dd>For variable bindings, the values of <i>FORMAT</i> vary upon what Rasqal supports but include 'simple' for a simple text format (default), 'xml' for the SPARQL Query Results XML format, 'csv' for SPARQL CSV, 'tsv' for SPARQL TSV, 'rdfxml' and 'turtle' for RDF syntax formats, and 'json' for a JSON version of the results.</dd> 
 
<dd>For RDF graph results, the values of <i>FORMAT</i> are 'ntriples' (N-Triples, default), 'rdfxml-abbrev' (RDF/XML Abbreviated), 'rdfxml' (RDF/XML), 'turtle' (Turtle), 'json' (RDF/JSON resource centric), 'json-triples' (RDF/JSON triples) or 'rss-1.0' (RSS 1.0, also an RDF/XML syntax).</dd> 
 
<dd>The exact list of formats depends on what <a href="/docs/linux/man/3-libraptor2/">libraptor2</a>(3) was built with but is given correct in the usage message with -h.</dd></dl>
<dl> 
<dt><b>-R, --results-input-format FORMAT</b></dt> 
<dd>Set the query results input <i>FORMAT</i></dd>
<dd>This is for use with -t and takes values of 'xml' for the SPARQL Query Results XML format,, 'csv' for SPARQL CSV,, 'tsv' for SPARQL TSV, 'turtle' and 'rdfxml' for RDF syntax formats.</dd></dl>
<dl> 
<dt><b>-t, --results-input FILE</b></dt> 
<dd>Read query results from <i>FILE</i></dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-c, --count</b></dt> 
<dd>Only count the triples and produce no other output.</dd> 
<dt><b>-d, --dump-query FORMAT</b></dt> 
<dd>Print the parsed query out in a given <i>FORMAT</i> one of 'none' (default), 'debug', 'structure' or 'sparql'</dd> 
<dt><b>-D, --data URI</b></dt> 
<dd>Add RDF data source URI (not a named graph). If no data sources are given, the query itself must point to the data such as via SPARQL FROM <i>uri</i> statements.</dd> 
<dt><b>-E, --ignore-errors</b></dt> 
<dd>Do not print error messages and do not exit with a non-0 status.</dd> 
<dt><b>-f, --feature NAME(=VALUE)</b></dt> 
<dd>Set query feature <i>NAME</i> to the <i>VALUE</i> or integer 1 if omitted. The known features can be shown with <b>-f help</b> or <b>--feature help</b>.</dd> 
<dt><b>-F, --format NAME</b></dt> 
<dd>Set the data source format <i>name</i> for subsequent data graphs called with <b>-D</b> / <b>--data</b> or <b>-G</b> / <b>--named</b>. The default if this is not specified is for the query engine to guess. The <i>name</i> is a Raptor parser name.</dd> 
<dt><b>-G, --named URI</b></dt> 
<dd>Add RDF data source URI (named graph)</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show a summary of the options.</dd> 
<dt><b>-n, --dryrun</b></dt> 
<dd>Prepare the query but do not execute it.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>No extra information messages.</dd> 
<dt><b>-s, --source URI</b></dt> 
<dd>Add RDF data source URI (named graph) <i>URI</i> by adding it to the list of query data source URIs. <i>FORMAT</i> to 'simple' (default) or 'xml' (an experimental XML format)</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print the rasqal library version and exit.</dd> 
<dt><b>-W, --warnings LEVEL</b></dt> 
<dd>Set the warning <i>LEVEL</i> in the range 0 (do not warn about anything) to 100 (show every warning). The Rasqal default is in the middle (50).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd><b>roqet sparql-query-file.rq</b></dd>
</dl>
<p>Run a SPARQL query contained in the local file sparql-query-file.rq. The data used would be described in FROM statements in the query file.</p>
<dl> 
 
<dd><b>roqet -q -i sparql http://example.org/sparql-query.rq</b></dd>
</dl>
<p>Run a SPARQL query that is in the web at URI http://example.org/sparql-query.rq without an extra messages (quiet, -q).</p>
<dl> 
 
<dd><b>roqet -q query-file.rq http://example.org/base/</b></dd>
</dl>
<p>Run an query (default languge SPARQL) from a local file query-file.rq but using base URI http://example.org/base/ to resolve any relative URIs.</p>
<dl> 
 
<dd><b>roqet -q -i sparql -r xml http://example.org/sparql-query.rq</b></dd>
</dl>
<p>Run a SPARQL query that is in the web at URI http://example.org/sparql-query.rq and format the results in the SPARQL Query Results XML format with no extra messages.</p>
<dl> 
 
<dd><b>roqet -i sparql -e 'SELECT * WHERE { ?s ?p ?o }' -D stuff.rdf</b></dd>
</dl>
<p>Run a SPARQL query given on the command line against data in the file stuff.rdf. The type of the file will be guessed and likely is of format RDF/XML.</p>
<dl> 
 
<dd><b>roqet -t result.srx -r html</b></dd>
</dl>
<p>Read a SPARQL query results in SPARQL Query Results XML format (default) and print it in HTML.</p>
<dl> 
 
<dd><b>roqet -t result.ttl -R turtle -r csv</b></dd>
</dl>
<p>Read a SPARQL query results in RDF/Turtle format and print it in CSV.</p> <h2>CONFORMING TO</h2>
<p><i>SPARQL 1.1 Query Language</i>, Steve Harris and Andy Seaborne (eds), W3C Recommendation, 21 March 2013 <a href="http://www.w3.org/TR/2013/REC-sparql11-query-20130321/">http://www.w3.org/TR/2013/REC-sparql11-query-20130321/</a></p>
<p><i>SPARQL Query Results XML Format (Second Edition)</i>, Sandro Hawke (Second Edition ed), Jeen Broekstra and Dave Beckett (eds), W3C Recommendation, 21 March 2013. <a href="http://www.w3.org/TR/2013/REC-rdf-sparql-XMLres-20130321/">http://www.w3.org/TR/2013/REC-rdf-sparql-XMLres-20130321/</a></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-librasqal/">librasqal</a>(3),</b><a href="/docs/linux/man/3-libraptor/">libraptor</a>(3)</p>  <h2>AUTHOR</h2>
<p>Dave Beckett - <a href="http://www.dajobe.org/">http://www.dajobe.org/</a></p>
