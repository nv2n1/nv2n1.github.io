---
title: "weight(1)"
name: "weight"
section: "1"
letter: "w"
url: "/docs/linux/man/1-weight/"
description: "weight – calculates sequence weights for an alignment"
---

<p>weight – calculates sequence weights for an alignment</p> <h2>SYNOPSIS</h2>
<pre><code>weight [-options] &lt;alignment file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>weight</b> command.</p>
<p><b>weight</b> is a program that calculates weights for a sequence alignment.</p> <h2>OPTIONS</h2>
<p>Available options:</p>
<dl> 
<dt><b>-b &lt;f&gt;</b></dt> 
<dd>Use BLOSUM weighting scheme at &lt;f&gt; fractional identity.</dd> 
<dt><b>-f &lt;f&gt;</b></dt> 
<dd>Filter out seqs w/ fractional ident &gt; &lt;x&gt; [0-1].</dd> 
<dt><b>-h</b></dt> 
<dd>Help; print version and usage info.</dd> 
<dt><b>-o &lt;file&gt;</b></dt> 
<dd>Save weight-annotated alignment in &lt;outfile&gt;.</dd> 
<dt><b>-p</b></dt> 
<dd>Use position based weight scheme (Henikoff &amp; Henikoff).</dd> 
<dt><b>-s &lt;n&gt;</b></dt> 
<dd>Sample &lt;n&gt; sequences at random into a new alignment.</dd> 
<dt><b>-v</b></dt> 
<dd>Use Voronoi weight scheme (Sibbald &amp; Argos).</dd> 
<dt><b>--informat &lt;s&gt;</b></dt> 
<dd>Specify alignment file format &lt;s&gt;. <br/> Allowed formats: SELEX, MSF, Clustal, a2m, PHYLIP.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress verbose banner.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>afetch</b>(1), <b>alistat</b>(1), <b>compalign</b>(1), <b>compstruct</b>(1), <b>revcomp</b>(1), <b>seqsplit</b>(1), <b>seqstat</b>(1), <b>sfetch</b>(1), <b>shuffle</b>(1), <b>sindex</b>(1), <b>sreformat</b>(1), <b>stranslate</b>(1),</p> <h2>AUTHOR</h2>
<pre>Sean Eddy
HHMI/Department of Genetics
Washington University School of Medicine
4444 Forest Park Blvd., Box 8510
St Louis, MO 63108 USA
Phone: 1-314-362-7666
FAX  : 1-314-362-2157
Email: eddy@genetics.wustl.edu</pre>
<pre>This manual page was written by Nelson A. de Oliveira &lt;naoliv@gmail.com&gt;,
for the Debian project (but may be used by others).</pre>
