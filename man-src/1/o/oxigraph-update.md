---
title: "oxigraph-update(1)"
name: "oxigraph-update"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oxigraph-update/"
description: "oxigraph-update – Execute a SPARQL update against the store"
---

<p>oxigraph-update – Execute a SPARQL update against the store</p> <h2>SYNOPSIS</h2>
<pre><code>oxigraph update &lt;-l|--location&gt; [-u|--update] [--update-file] [--update-base] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Execute a SPARQL update against the store</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--location</b> <i>&lt;LOCATION&gt;</i></dt> 
<dd>Directory in which Oxigraph data are persisted</dd> 
<dt><b>-u</b>, <b>--update</b> <i>&lt;UPDATE&gt;</i></dt> 
<dd>The SPARQL update to execute <p>If no query or query file are given, stdin is used.</p> </dd> 
<dt><b>--update-file</b> <i>&lt;UPDATE_FILE&gt;</i></dt> 
<dd>File in which the update is stored <p>If no update or update file are given, stdin is used.</p> </dd> 
<dt><b>--update-base</b> <i>&lt;UPDATE_BASE&gt;</i></dt> 
<dd>Base IRI of the update</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
