---
title: "oxigraph-dump(1)"
name: "oxigraph-dump"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oxigraph-dump/"
description: "oxigraph-dump – Dump the store content into a file"
---

<p>oxigraph-dump – Dump the store content into a file</p> <h2>SYNOPSIS</h2>
<pre><code>oxigraph dump &lt;-l|--location&gt; [-f|--file] [--format] [--graph] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Dump the store content into a file</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--location</b> <i>&lt;LOCATION&gt;</i></dt> 
<dd>Directory in which Oxigraph data are persisted</dd> 
<dt><b>-f</b>, <b>--file</b> <i>&lt;FILE&gt;</i></dt> 
<dd>File to dump to <p>If no file is given, stdout is used. In this case, the output format must be specified using the --format option.</p> </dd> 
<dt><b>--format</b> <i>&lt;FORMAT&gt;</i></dt> 
<dd>The format of the file(s) to dump <p>It can be an extension like &quot;nt&quot; or a MIME type like &quot;application/n-triples&quot;.</p> <p>By default, the format is guessed from the target file extension.</p> </dd> 
<dt><b>--graph</b> <i>&lt;GRAPH&gt;</i></dt> 
<dd>Name of the graph to dump <p>Use &quot;default&quot; to dump the default graph.</p> <p>By default, all graphs are dumped if the output format supports datasets. If the format does not support named graphs, then this parameter must be set.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
