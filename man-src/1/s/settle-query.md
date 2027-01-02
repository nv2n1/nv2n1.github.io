---
title: "settle-query(1)"
name: "settle-query"
section: "1"
letter: "s"
url: "/docs/linux/man/1-settle-query/"
description: "settle query – query the database"
---

<p>settle query – query the database</p> <h2>SYNOPSIS</h2>
<pre><code>settle {query|-Q} [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>query the database</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--title</b> &lt;REGEX&gt;</dt> 
<dd>keep Zettel with a matching title</dd> 
<dt><b>-p</b>, <b>--project</b> &lt;REGEX&gt;</dt> 
<dd>keep Zettel that are in the matching projects</dd> 
<dt><b>-g</b>, <b>--tag</b> &lt;REGEX&gt;</dt> 
<dd>keep Zettel that have a matching tag name</dd> 
<dt><b>-x</b>, <b>--text</b> &lt;REGEX&gt;</dt> 
<dd>keep Zettel that contain some text</dd> 
<dt><b>-l</b>, <b>--links</b> &lt;REGEX&gt;</dt> 
<dd>keep Zettel that have links to the matching Zettel</dd> 
<dt><b>-b</b>, <b>--backlinks</b> &lt;REGEX&gt;</dt> 
<dd>keep Zettel that have links from the matching Zettel</dd> 
<dt><b>-o</b>, <b>--loners</b></dt> 
<dd>keep Zettel that don't have any links to and fro</dd> 
<dt><b>-f</b>, <b>--format</b> &lt;FORMAT&gt;</dt> 
<dd>print formatted</dd> 
<dt><b>-s</b>, <b>--link_sep</b> &lt;SEPARATOR&gt;</dt> 
<dd>specify separator for links and backlinks in formatted output</dd> 
<dt><b>--graph</b> &lt;GRAPH&gt;</dt> 
<dd>turn the query results into a graph: 'dot', 'json' or 'vizk'</dd> 
<dt><b>-e</b>, <b>--exact</b></dt> 
<dd>match everything exactly, disabling regex</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help</dd>
</dl>
