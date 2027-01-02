---
title: "rdfgraphisomorphism(1)"
name: "rdfgraphisomorphism"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdfgraphisomorphism/"
description: "rdfgraphisomorphism: – A commandline tool for testing if RDF graphs are isomorpic"
---

<p>rdfgraphisomorphism: – A commandline tool for testing if RDF graphs are isomorpic</p> <h2>SYNOPSIS</h2>
<pre><code>rdfgraphisomorphism [options] file1 file2 ... fileN</code></pre><h2>DESCRIPTION</h2>
<p>A commandline tool for testing if RDF graphs are isomorpic, i.e. equal if BNode labels are ignored.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-s</b>, <b>--stdin</b></dt> 
<dd>Load from STDIN as well</dd> 
<dt><b>--format</b>=<i>RDF_FORMAT</i></dt> 
<dd>The format of the RDF document(s) to compare</dd>
<dd>One of 'xml','n3','trix', 'nt', or 'rdfa'. The default is xml</dd></dl> <h2>AUTHOR</h2>
<p>This manual page was written by Olivier Berger &lt;obergix@debian.org&gt;, for the Debian distribution.</p>
