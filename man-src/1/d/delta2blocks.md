---
title: "delta2blocks(1)"
name: "delta2blocks"
section: "1"
letter: "d"
url: "/docs/linux/man/1-delta2blocks/"
description: "delta2blocks – extra tool for mummer from patch of mugsy to sort alignments delta2maf - extra tool for mummer from patch of mugsy to sort alignments"
---

<p>delta2blocks – extra tool for mummer from patch of mugsy to sort alignments <br/> delta2maf - extra tool for mummer from patch of mugsy to sort alignments</p> <h2>SYNOPSIS</h2>
<pre><code>delta2blocks [options]&lt;deltafile&gt;&lt;refID&gt;&lt;qryID&gt;
delta2maf [options]&lt;deltafile&gt;&lt;refID&gt;&lt;qryID&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help information</dd> 
<dt><b>-q</b></dt> 
<dd>Sort alignments by the query start coordinate</dd> 
<dt><b>-r</b></dt> 
<dd>Sort alignments by the reference start coordinate</dd> 
<dt><b>-w</b> int</dt> 
<dd>Set the screen width - default is 60</dd> 
<dt><b>-x</b> int</dt> 
<dd>Set the matrix type - default is 2 (BLOSUM 62), other options include 1 (BLOSUM 45) and 3 (BLOSUM 80) <br/> note: only has effect on amino acid alignments</dd>
</dl>
<p>Input is the .delta output of either the &quot;nucmer&quot; or the &quot;promer&quot; program passed on the command line.</p>
<p>Output is to stdout, and consists of all the alignments between the query and reference sequences identified on the command line.</p>
<p>NOTE: No sorting is done by default, therefore the alignments will be ordered as found in the &lt;deltafile&gt; input.</p> <h2>SEE ALSO</h2>
<p>This tool originates from mugsy that provides a code copy of mummer with additional patches. The source can be found in SVN svn://svn.code.sf.net/p/mugsy/code/trunk</p>
