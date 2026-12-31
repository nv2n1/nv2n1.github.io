---

title: "rdfproc(1)"
name: "rdfproc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdfproc/"
description: "rdfproc – Redland RDF processor utility"
---

<p>rdfproc – Redland RDF processor utility</p> <h2>SYNOPSIS</h2>
<pre><code>rdfproc [options] store-name command arg...</code></pre><h2>EXAMPLE</h2>
<pre><b>rdfproc test parse http://planetrdf.com/guide/rss.rdf</b>
<b>rdfproc test print</b>
<b>rdfproc test serialize ntriples</b></pre> <h2>DESCRIPTION</h2>
<p>The <b>rdfproc</b> utility allows parsing, querying, manipulating and serializing of RDF content using the <b>Redland</b> RDF library. The <i>store-name</i> is a Redland store name, typically a short identifier. The arguments to <i>command</i> vary and are explained in section COMMANDS below.</p> <h2>OPTIONS</h2>
<p>rdfproc uses the usual GNU command line syntax, with long options starting with two dashes (`-') if supported by the getopt_long function. Otherwise the short options are only available.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a summary of the options.</dd> 
<dt><b>-c, --contexts</b></dt> 
<dd>Use a store with Redland contexts.</dd> 
<dt><b>-n, --new</b></dt> 
<dd>Make a new store, overwriting any existing one.</dd> 
<dt><b>-o, --output <i>FORMAT</i></b></dt> 
<dd>Set the output FORMAT for sequences of triples, such as from a search (find command) to a Redland serializer. Use -h or -o help to see the full list of supported formats.</dd> 
<dt><b>-p, --password</b></dt> 
<dd>Read the storage option 'password' from standard input. Terminated by end of line ('\n') or end of file. This is equivalent to setting it using -t or --storage-options but does not require exposing the password in the argument list.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress informational messages (that go to stderr)</dd> 
<dt><b>-r, --results <i>FORMAT</i></b></dt> 
<dd>Set the query results syntax format. Use -h or -r help to see the full list of query result formats.</dd>
<dd>The exact list of formats depends on what <a href="/docs/linux/man/3-libraptor/">libraptor</a>(3) was built with but is given correct in the usage message with -h.</dd></dl>
<dl> 
<dt><b>-s, --storage <i>TYPE</i></b></dt> 
<dd>Set the Redland storage type (default 'hashes'). If environment variable RDFPROC_STORAGE_TYPE is set, the storage type given here will override it. Use -h or -s help to see the full list of query result formats.</dd> 
<dt><b>-t, --storage-options <i>OPTIONS</i></b></dt> 
<dd>Set options for the the Redland storage, default is &quot;hash-type='bdb',dir='.'&quot; to match the default storage &quot;hashes&quot;. For storages types such as 'mysql' that need extra options this would typically be something like &quot;host='hostname',database='dbname',user='abc',password='pass'&quot;. If environment variable RDFPROC_STORAGE_OPTIONS is set, the storage options given here will be applied afterwards.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print the Redland version and exit.</dd> 
<dt><b>-V, --verbose</b></dt> 
<dd>Show informational messages on stderr.</dd>
</dl> <h2>COMMANDS</h2>
<p>Where a node is allowed, such as <i>NODE</i>, <i>SUBJECT</i>, <i>PREDICATE</i> or <i>OBJECT</i> below, simple heuristics are used to guess which are blank node identifiers, URIs or literals (to add a statement with a literal, use add-typed). If the item starts with _: then it is assumed to be a blank node identifier, otherwise if it matches something:// it is assumed to be a URI, otherwise it is a literal. Literals are only allowed as objects of statements and blank nodes are not allowed as predicates.</p>
<dl> 
<dt><b>add </b><i>SUBJECT</i><b> </b><i>PREDICATE</i><b> </b><i>OBJECT</i><b> </b><i>[CONTEXT]</i><b></b></dt> 
<dd>Add the given triple to graph, in the optional Redland context if the <i>CONTEXT</i> node is given.  </dd> 
<dt><b>add-typed </b><i>SUBJECT</i><b> </b><i>PREDICATE</i><b> </b><i>OBJECT</i><b> </b><i>OBJECT-LANG</i><b> </b><i>OBJECT-URI</i><b> </b><i>[CONTEXT]</i><b></b></dt> 
<dd>Add the triple with the datatyped literal object to the graph, in the optional Redland context if <i>CONTEXT</i> is given.  </dd> 
<dt><b>arc </b><i>SUBJECT</i><b> </b><i>OBJECT</i><b></b></dt> 
 
<dt><b>arcs </b><i>SUBJECT</i><b> </b><i>OBJECT</i><b></b></dt> 
<dd>Show one node/all nodes that match triples (<i>SUBJECT</i>, ?, <i>OBJECT</i>)  </dd> 
<dt><b>arcs-in </b><i>NODE</i><b></b></dt> 
<dd>Show all properties of triples with <i>NODE</i> as a subject.  </dd> 
<dt><b>arcs-out </b><i>NODE</i><b></b></dt> 
<dd>Show all properties of triples with <i>NODE</i> as an object.  </dd> 
<dt><b>contains </b><i>SUBJECT</i><b> </b><i>PREDICATE</i><b> </b><i>OBJECT</i><b></b></dt> 
<dd>Check if the given triple is in the graph.  </dd> 
<dt><b>contexts</b></dt> 
<dd>List all the contexts in the graph (if contexts are enabled).  </dd> 
<dt><b>find </b><i>SUBJECT</i><b>|- </b><i>PREDICATE</i><b>|- </b><i>OBJECT</i><b>|- [</b><i>CONTEXT</i><b>]</b></dt> 
<dd>Find matching triples to the given statement where - stands for a blank that matches any node. If <i>CONTEXT</i> is given, only search for triples in that context node.  </dd> 
<dt><b>has-arc-in </b><i>NODE</i><b> </b><i>ARC</i><b></b></dt> 
<dd>Check that there is a triple with <i>NODE</i> as a subject and <i>ARC</i> as a predicate.  </dd> 
<dt><b>has-arc-out </b>NODE<b> </b><i>ARC</i><b></b></dt> 
<dd>Check that there is a triple with <i>NODE</i> as a object and <i>ARC</i> as a predicate.  </dd> 
<dt><b>parse </b><i>URI|FILENAME</i><b> [</b><i>SYNTAX|</i><b> [</b><i>BASE URI</i><b>]]</b></dt> 
<dd>Parse syntax at <i>URI</i> into the graph using <i>SYNTAX</i> which can be one of <i>rdfxml</i> (RDF/XML, default), <i>ntriples</i>, <i>turtle</i>, <i>rss-tag-soup</i> (for all RSS and Atoms), <i>grddl</i> and <i>guess</i> to use content hints and protocol information to work it out. (This list changes faster than this manual page) If <i>FILENAME</i> is a existing file, the appropriate URI will be generated for it. If parsing returns errors, the return code will be non-0.  </dd> 
<dt><b>parse-stream </b><i>URI|FILENAME</i><b> [</b><i>SYNTAX</i><b> [</b><i>BASE URI</i><b> [</b><i>CONTEXT</i><b>]]</b></dt> 
<dd>Streaming parse syntax at URI into the graph using <i>SYNTAX</i> which can be one of <i>rdfxml</i> (RDF/XML, default) or <i>ntriples</i>. If <i>FILENAME</i> is an existing file, the appropriate URI will be generated for it. If the optional <i>CONTEXT</i><i> URI is given,</i> <i>the triples are added to that context.</i> <i>If parsing returns errors, the return code will be non-0.</i>  </dd> 
<dt><b>print</b></dt> 
<dd>Print the graph triples in a simple format showing context nodes if present.  </dd> 
<dt><b>query </b><i>NAME</i><b>|- </b><i>URI</i><b>|- </b><i>QUERY-STRING</i><b></b></dt> 
<dd>Run <i>QUERY-STRING</i><i> query in language </i><i>NAME</i> returning variable bindings, a boolean or RDF graph depending on the query. Query language can be 'sparql' or 'rdql'.  </dd> 
<dt><b>remove </b><i>SUBJECT</i><b> </b><i>PREDICATE</i><b> </b><i>OBJECT</i><b> </b><i>[CONTEXT]</i><b></b></dt> 
<dd>Remove the given triple graph, in the optional Redland context if <i>CONTEXT</i> is given.  </dd> 
<dt><b>remove-context </b><i>CONTEXT</i><b></b></dt> 
<dd>Remove all triples in the graph with the Redland context <i>CONTEXT</i>.  </dd> 
<dt><b>serialize [</b><i>SYNTAX</i><b> [</b><i>URI</i><b> [</b><i>MIME-TYPE</i><b>]]]</b></dt> 
<dd>Serializes the graph to a syntax with a particular ISYNTAX <i>URI</i> or Internet Media Type/MIME Type. The default is RDF/XML (<i>NAME</i> &quot;rdfxml&quot;, MIME Type &quot;application/rdf/xml&quot;) if none of the above are given. Other alternatives are &quot;ntriples&quot; (no MIME Type).  </dd> 
<dt><b>source </b><i>PREDICATE</i><b> </b><i>OBJECT</i><b></b></dt> 
 
<dt><b>sources </b><i>PREDICATE</i><b> </b><i>OBJECT</i><b></b></dt> 
<dd>Show one node/all nodes that match triples (?, <i>PREDICATE</i>, <i>OBJECT</i>)  </dd> 
<dt><b>target </b><i>SUBJECT</i><b> </b><i>PREDICATE</i><b></b></dt> 
 
<dt><b>targets </b><i>SUBJECT</i><b> </b><i>PREDICATE</i><b></b></dt> 
<dd>Show one node/all nodes that match triples (<i>SUBJECT</i>, <i>PREDICATE</i>, ?)  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>RDFPROC_STORAGE_OPTIONS can be set to provide storage options instead of using the option -t, --storage-options <i>OPTIONS</i>. When both are given, command options are applied last.</p>
<p>RDFPROC_STORAGE_TYPE can be set to provide a storage type instead of using the option -s, --storage <i>TYPE</i>. When both are given, the storage type from the command is used.</p> <h2>CONFORMING TO</h2>
<p><i>RDF/XML Syntax (Revised)</i>, W3C Recommendation, <a href="http://www.w3.org/TR/rdf-syntax-grammar/">http://www.w3.org/TR/rdf-syntax-grammar/</a></p>
<p><i>N-Triples</i>, in <i>RDF Test Cases</i>, Jan Grant and Dave Beckett (eds.) W3C Recommendation, <a href="http://www.w3.org/TR/rdf-testcases/#ntriples">http://www.w3.org/TR/rdf-testcases/#ntriples</a></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-redland/">redland</a>(3), <a href="/docs/linux/man/3-libraptor/">libraptor</a>(3), <a href="/docs/linux/man/1-rapper/">rapper</a>(1)</p> <h2>AUTHOR</h2>
<p>Dave Beckett - <a href="http://www.dajobe.org/">http://www.dajobe.org/</a></p>
