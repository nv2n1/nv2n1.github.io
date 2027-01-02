---
title: "oxigraph(1)"
name: "oxigraph"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oxigraph/"
description: "oxigraph – Oxigraph CLI tool and SPARQL HTTP server"
---

<p>oxigraph – Oxigraph CLI tool and SPARQL HTTP server</p> <h2>SYNOPSIS</h2>
<pre><code>oxigraph [-h|--help] [-V|--version] &lt;subcommands&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Oxigraph CLI tool and SPARQL HTTP server</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt>oxigraph-serve(1)</dt> 
<dd>Start Oxigraph HTTP server in read-write mode</dd> 
<dt>oxigraph-serve-read-only(1)</dt> 
<dd>Start Oxigraph HTTP server in read-only mode</dd> 
<dt>oxigraph-backup(1)</dt> 
<dd>Create a database backup into a target directory</dd> 
<dt>oxigraph-load(1)</dt> 
<dd>Load file(s) into the store</dd> 
<dt>oxigraph-dump(1)</dt> 
<dd>Dump the store content into a file</dd> 
<dt>oxigraph-query(1)</dt> 
<dd>Execute a SPARQL query against the store</dd> 
<dt>oxigraph-update(1)</dt> 
<dd>Execute a SPARQL update against the store</dd> 
<dt>oxigraph-optimize(1)</dt> 
<dd>Optimize the database storage</dd> 
<dt>oxigraph-convert(1)</dt> 
<dd>Convert an RDF file from one format to another</dd> 
<dt>oxigraph-help(1)</dt> 
<dd>Print this message or the help of the given subcommand(s)</dd>
</dl> <h2>VERSION</h2>
<p>v0.5.10</p>
