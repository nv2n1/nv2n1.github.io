---
title: "stranslate(1)"
name: "stranslate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stranslate/"
description: "stranslate – translate a nucleic acid sequence to protein ORFs"
---

<p>stranslate – translate a nucleic acid sequence to protein ORFs</p> <h2>SYNOPSIS</h2>
<pre><code>stranslate [-options] &lt;seqfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>stranslate</b> command.</p>
<p><b>stranslate</b> is a program that creates a file of all possible protein ORFs, given an input nucleic acid sequence.</p> <h2>OPTIONS</h2>
<p>Available options:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Translate in full, with stops; no individual ORFs.</dd> 
<dt><b>-h</b></dt> 
<dd>Help; show brief usage and version info.</dd> 
<dt><b>-l &lt;minlen&gt;</b></dt> 
<dd>Report only ORFs greater than minlen (default 20).</dd> 
<dt><b>-m</b></dt> 
<dd>Require ORFs to start with AUG/Met.</dd> 
<dt><b>-o &lt;outfile&gt;</b></dt> 
<dd>Save results in output file.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet; silence banner, for piping or redirection.</dd> 
<dt><b>-s &lt;stopchar&gt;</b></dt> 
<dd>With <b>-a</b>, set stop character to &lt;stopchar&gt;.</dd> 
<dt><b>--tetrahymena</b></dt> 
<dd>Use the Tetrahymena/Oxytricha genetic code.</dd> 
<dt><b>--watson</b></dt> 
<dd>Only do the top strand (frames 0/1/2).</dd> 
<dt><b>--crick</b></dt> 
<dd>Only do the bottom strand (frames 3/4/5).</dd>
</dl> <h2>NOTE TO DEBIAN USERS</h2>
<p>The original program name is <b>translate</b>. It was renamed to <b>stranslate</b> to avoid conflict with another program of the same name.</p> <h2>SEE ALSO</h2>
<p><b>afetch</b>(1), <b>alistat</b>(1), <b>compalign</b>(1), <b>compstruct</b>(1), <b>revcomp</b>(1), <b>seqsplit</b>(1), <b>seqstat</b>(1), <b>sfetch</b>(1), <b>shuffle</b>(1), <b>sindex</b>(1), <b>sreformat</b>(1), <b>weight</b>(1).</p> <h2>AUTHOR</h2>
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
