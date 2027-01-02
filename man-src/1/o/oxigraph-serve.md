---
title: "oxigraph-serve(1)"
name: "oxigraph-serve"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oxigraph-serve/"
description: "oxigraph-serve – Start Oxigraph HTTP server in read-write mode"
---

<p>oxigraph-serve – Start Oxigraph HTTP server in read-write mode</p> <h2>SYNOPSIS</h2>
<pre><code>oxigraph serve [-l|--location] [-b|--bind] [--cors] [--union-default-graph] [--timeout-s] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Start Oxigraph HTTP server in read-write mode</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b>, <b>--location</b> <i>&lt;LOCATION&gt;</i></dt> 
<dd>Directory in which the data should be persisted <p>If not present, an in-memory storage will be used.</p> </dd> 
<dt><b>-b</b>, <b>--bind</b> <i>&lt;BIND&gt;</i> [default: localhost:7878]</dt> 
<dd>Host and port to listen to</dd> 
<dt><b>--cors</b></dt> 
<dd>Allows cross-origin requests</dd> 
<dt><b>--union-default-graph</b></dt> 
<dd>If the SPARQL queries should look for triples in all the dataset graphs by default (i.e., without `GRAPH` operations) <p>This is equivalent as setting the union-default-graph option in all SPARQL queries</p> </dd> 
<dt><b>--timeout-s</b> <i>&lt;TIMEOUT_S&gt;</i></dt> 
<dd>Timeout for request processing in seconds <p>Currently only used for SPARQL queries</p> <p>Might be used to set up things like HTTP query timeout</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
