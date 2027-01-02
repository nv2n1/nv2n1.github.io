---
title: "oxigraph-query(1)"
name: "oxigraph-query"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oxigraph-query/"
description: "oxigraph-query – Execute a SPARQL query against the store"
---

<p>oxigraph-query – Execute a SPARQL query against the store</p> <h2>SYNOPSIS</h2>
<pre><code>oxigraph query &lt;-l|--location&gt; [-q|--query] [--query-file] [--query-base] [-r|--results-file] [--results-format] [--explain] [--explain-file] [--stats] [--union-default-graph] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Execute a SPARQL query against the store</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--location</b> <i>&lt;LOCATION&gt;</i></dt> 
<dd>Directory in which Oxigraph data are persisted</dd> 
<dt><b>-q</b>, <b>--query</b> <i>&lt;QUERY&gt;</i></dt> 
<dd>The SPARQL query to execute <p>If no query or query file are given, stdin is used.</p> </dd> 
<dt><b>--query-file</b> <i>&lt;QUERY_FILE&gt;</i></dt> 
<dd>File in which the query is stored <p>If no query or query file are given, stdin is used.</p> </dd> 
<dt><b>--query-base</b> <i>&lt;QUERY_BASE&gt;</i></dt> 
<dd>Base IRI of the query</dd> 
<dt><b>-r</b>, <b>--results-file</b> <i>&lt;RESULTS_FILE&gt;</i></dt> 
<dd>File in which the query results will be stored <p>If no file is given, stdout is used. In this case, the output format must be specified using the --format option.</p> </dd> 
<dt><b>--results-format</b> <i>&lt;RESULTS_FORMAT&gt;</i></dt> 
<dd>The results format <p>It can be an extension like &quot;nt&quot; or a MIME type like &quot;application/n-triples&quot;.</p> <p>By default, the format is guessed from the results file extension.</p> </dd> 
<dt><b>--explain</b></dt> 
<dd>Print to stderr a human-readable explanation of the query evaluation <p>Use the --stats option to print also query evaluation statistics.</p> </dd> 
<dt><b>--explain-file</b> <i>&lt;EXPLAIN_FILE&gt;</i></dt> 
<dd>Write to the given file an explanation of the query evaluation <p>If the file extension is &quot;.json&quot; the JSON format is used, if &quot;.txt&quot; a human-readable format is used.</p> <p>Use the --stats option to print also query evaluation statistics.</p> </dd> 
<dt><b>--stats</b></dt> 
<dd>Compute some evaluation statistics to print as part of the query explanations <p>Beware, computing the statistics adds some overhead to the evaluation runtime.</p> </dd> 
<dt><b>--union-default-graph</b></dt> 
<dd>If the SPARQL queries should look for triples in all the dataset graphs by default (ie. without `GRAPH` operations)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
