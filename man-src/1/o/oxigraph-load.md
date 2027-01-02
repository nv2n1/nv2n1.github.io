---
title: "oxigraph-load(1)"
name: "oxigraph-load"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oxigraph-load/"
description: "oxigraph-load – Load file(s) into the store"
---

<p>oxigraph-load – Load file(s) into the store</p> <h2>SYNOPSIS</h2>
<pre><code>oxigraph load &lt;-l|--location&gt; [-f|--file] [--format] [--non-atomic] [--base] [--lenient] [--graph] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Load file(s) into the store</p>
<p>Feel free to enable the --lenient option if you know your input is valid to get better performances, or if you want to load slightly invalid files like Wikidata dumps.</p>
<p>Files are loaded atomically, either the file is fully loaded into the store or not at all.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--location</b> <i>&lt;LOCATION&gt;</i></dt> 
<dd>Directory in which Oxigraph data are persisted</dd> 
<dt><b>-f</b>, <b>--file</b> [<i>&lt;FILE&gt;...</i>]</dt> 
<dd>File(s) to load <p>If multiple files are provided, they are loaded in parallel.</p> <p>If no file is given, stdin is used as if it were the input file content. In this case, the content format must be specified using the --format option.</p> </dd> 
<dt><b>--format</b> <i>&lt;FORMAT&gt;</i></dt> 
<dd>The format of the file(s) to load <p>It can be an extension like &quot;nt&quot; or a MIME type like &quot;application/n-triples&quot;.</p> <p>By default, the format is guessed from the loaded file extension.</p> </dd> 
<dt><b>--non-atomic</b></dt> 
<dd>Saves data to the database during loading, instead of only doing it at the end. <p>This lowers disk space usage by allowing rocksdb to compact and compress, at the expense of CPU usage, and write amplification.</p> </dd> 
<dt><b>--base</b> <i>&lt;BASE&gt;</i></dt> 
<dd>Base IRI of the file(s) to load</dd> 
<dt><b>--lenient</b></dt> 
<dd>Attempt to keep loading even if the data file is invalid <p>This disables most of the validation on RDF content.</p> </dd> 
<dt><b>--graph</b> <i>&lt;GRAPH&gt;</i></dt> 
<dd>Name of the graph to load the data to <p>By default, the default graph is used.</p> <p>Only available when loading a graph file (N-Triples, Turtle...) and not a dataset file (N-Quads, TriG...).</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
