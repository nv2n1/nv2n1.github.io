---
title: "simplegraph.pl(1)"
name: "simplegraph-pl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-simplegraph-pl/"
description: "simplegraph.pl – Provides dotplot/chaos style plot of murasaki alignments"
---

<p>simplegraph.pl – Provides dotplot/chaos style plot of murasaki alignments</p> <h2>SYNOPSIS</h2>
<pre><code>simplegraph.pl &lt;murasaki ailgnment file&gt; [-output=&lt;output prefix&gt;]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>murasaki alignment file</b> The main one outputted by murasaki.</dt> 
 
<dt>--output Prefix for output files.</dt> 
 
<dt>--nostitch Don't draw lines for stitch file breaks.</dt> 
 
<dt>--signed</dt> 
<dd>Leave signedness alone (otherwise absolute coordinates are drawn)</dd> 
<dt>--keepplot</dt> 
<dd>Keep the file containing the gnuplot commands (helpful if you want to run gnuplot interactively).</dd> 
<dt>--interactive=&lt;S&gt;</dt> 
<dd>Run gnuplot interactively for some set of sequences &lt;S&gt; (default all)</dd> 
<dt>--order=&lt;S&gt; Reorder input sequences on the fly (or consider only a subset)</dt> 
<dd>&lt;S&gt; can be specified as a simple permutation like 201 (which would mean sequence 2, then 0, then 1), or if you have more than 10 sequences you can separate digits with any non-digit character (eg: &quot;2,0,1&quot;).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Draws graphs of murasaki alignments.</p>
