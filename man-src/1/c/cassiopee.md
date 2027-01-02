---
title: "cassiopee(1)"
name: "cassiopee"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cassiopee/"
description: "cassiopee – index and search tool in genomic sequences"
---

<p>cassiopee – index and search tool in genomic sequences</p> <h2>SYNOPSIS</h2>
<pre><code>cassiopee [Options] &lt;sequence&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Cassiopee index and search library C implementation. It is a complete rewrite of the ruby Cassiopee gem. It scans an input genomic sequence (dna/rna/protein) and search for a subsequence with exact match or allowing substitutions (Hamming distance) and/or insertion/deletions.</p> <h2>OPTIONS</h2>
<p><b>-l</b>: maximum index depth / maximum pattern size</p>
<p><b>-u</b>: save index for later use</p>
<p><b>-s</b>: sequence to index</p>
<p><b>-p</b>: pattern to search</p>
<p><b>-f</b>: file containing pattern to search</p>
<p><b>-o</b>: output file</p>
<p><b>-r</b>: apply tree reduction</p>
<p><b>-m</b>: search mode: 0=DNA, 1=RNA, 2=Protein</p>
<p><b>-a</b>: allow alphabet ambiguity search</p>
<p><b>-n</b>: max consecutive N allowed matches in search</p>
<p><b>-e</b>: max substitution allowed matches in search</p>
<p><b>-i</b>: max indel allowed matches in search</p>
<p><b>-g</b>: generates a dot file of the graph</p>
<p><b>-d</b>: max depth of the graph</p>
<p><b>-t</b>: output format: 0:tsv (default), 1:json</p>
<p><b>-x</b>: minimum position in sequence</p>
<p><b>-y</b>: maximum position in sequence</p>
<p><b>-v</b>: show version</p>
<p><b>-h</b>: show this message</p>
