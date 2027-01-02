---
title: "nauty-showg(1)"
name: "nauty-showg"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nauty-showg/"
description: "nauty-showg – graph-processing utility from the nauty suite"
---

<p>nauty-showg – graph-processing utility from the nauty suite</p> <h2>SYNOPSIS</h2>
<pre><code>showg [-p#:#l#o#Ftq] [-a|-A|-c|-d|-e] [infile [outfile]]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Write graphs in human-readable format.</dd> 
 
<dd>infile is the input file in graph6, sparse6 or digraph6 format</dd> 
 
<dd>This program does not support incremental sparse6 files; use listg.</dd> 
 
<dd>outfile is the output file Defaults are standard input and standard output.</dd>
</dl>
<p><b>-p</b>#, <b>-p</b>#:#, <b>-p</b>#-# : only display one graph or a sequence of</p>
<dl> 
<dt>graphs.</dt> 
<dd>The first graph is number 1. A second number</dd>
<dd>which is empty or zero means infinity.</dd></dl>
<dl> 
<dt><b>-a</b></dt> 
<dd>: write the adjacency matrix</dd> 
<dt><b>-A</b></dt> 
<dd>: same as <b>-a</b> with a space between entries</dd> 
<dt><b>-d</b></dt> 
<dd>: write output to satisfy dreadnaut</dd> 
<dt><b>-c</b></dt> 
<dd>: write compact dreadnaut form with minimal line-breaks</dd> 
<dt><b>-e</b></dt> 
<dd>: write a list of edges, preceded by the order and the</dd>
<dd>number of edges</dd></dl>
<p><b>-o</b># : specify number of first vertex (default is 0)</p>
<dl> 
<dt><b>-t</b></dt> 
<dd>: write upper triangle only (affects <b>-a</b>, <b>-A</b>, <b>-d</b> and default)</dd> 
<dt><b>-F</b></dt> 
<dd>: write a form-feed after each graph except the last</dd>
</dl>
<p><b>-l</b># : specify screen width limit (default 78, 0 means no limit)</p>
<dl> 
 
<dd>This is not currently implemented with <b>-a</b> or <b>-A</b>.</dd>
</dl>
<dl> 
<dt><b>-q</b></dt> 
<dd>: suppress auxiliary output</dd>
</dl>
<p><b>-a</b>, <b>-A</b>, <b>-c</b>, <b>-d</b> and <b>-e</b> are incompatible.</p>
