---
title: "oxigraph-convert(1)"
name: "oxigraph-convert"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oxigraph-convert/"
description: "oxigraph-convert – Convert an RDF file from one format to another"
---

<p>oxigraph-convert – Convert an RDF file from one format to another</p> <h2>SYNOPSIS</h2>
<pre><code>oxigraph convert [-f|--from-file] [--from-format] [--from-base] [-t|--to-file] [--to-format] [--to-base] [--lenient] [--from-graph] [--from-default-graph] [--to-graph] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Convert an RDF file from one format to another</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--from-file</b> <i>&lt;FROM_FILE&gt;</i></dt> 
<dd>File to convert from <p>If no file is given, stdin is used as if it were the input file content. In this case, the content format must be specified using the --format option.</p> </dd> 
<dt><b>--from-format</b> <i>&lt;FROM_FORMAT&gt;</i></dt> 
<dd>The format of the file(s) to convert from <p>It can be an extension like &quot;nt&quot; or a MIME type like &quot;application/n-triples&quot;.</p> <p>By default, the format is guessed from the input file extension.</p> </dd> 
<dt><b>--from-base</b> <i>&lt;FROM_BASE&gt;</i></dt> 
<dd>Base IRI of the file to read</dd> 
<dt><b>-t</b>, <b>--to-file</b> <i>&lt;TO_FILE&gt;</i></dt> 
<dd>File to convert to <p>If no file is given, stdout is used. In this case, the output format must be specified using the --to-format option.</p> </dd> 
<dt><b>--to-format</b> <i>&lt;TO_FORMAT&gt;</i></dt> 
<dd>The format of the file(s) to convert to <p>It can be an extension like &quot;nt&quot; or a MIME type like &quot;application/n-triples&quot;.</p> <p>By default, the format is guessed from the target file extension.</p> </dd> 
<dt><b>--to-base</b> <i>&lt;TO_BASE&gt;</i></dt> 
<dd>Base IRI of the file to write</dd> 
<dt><b>--lenient</b></dt> 
<dd>Attempt to keep converting even if the data file is invalid <p>This disables most of the validation on RDF content.</p> </dd> 
<dt><b>--from-graph</b> <i>&lt;FROM_GRAPH&gt;</i></dt> 
<dd>Only load the given named graph from the input file <p>By default, all graphs are loaded.</p> </dd> 
<dt><b>--from-default-graph</b></dt> 
<dd>Only load the default graph from the input file</dd> 
<dt><b>--to-graph</b> <i>&lt;TO_GRAPH&gt;</i></dt> 
<dd>Name of the graph to map the default graph to <p>By default, the default graph is used.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
