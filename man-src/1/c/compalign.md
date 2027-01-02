---
title: "compalign(1)"
name: "compalign"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compalign/"
description: "compalign – compare two multiple alignments"
---

<p>compalign – compare two multiple alignments</p> <h2>SYNOPSIS</h2>
<pre><code>compalign [-options] &lt;trusted-alignment&gt; &lt;test-alignment&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>compalign</b> calculates the fractional &quot;identity&quot; between the trusted alignment and the test alignment. The two files must contain exactly the same sequences, in exactly the same order.</p>
<p>The identity of the multiple sequence alignments is defined as the averaged identity over all N(N-1)/2 pairwise alignments.</p>
<p>The fractional identity of two sets of pairwise alignments is in turn defined as follows (for aligned known sequences k1 and k2, and aligned test sequences t1 and t2):</p>

<pre>	matched columns / total columns
	where total columns = the total number of columns in which there is
	a valid (nongap) symbol in k1 or k2;
	matched columns = the number of columns in which one of the
	following is true:
		k1 and k2 both have valid symbols at a given column; t1 and t2
		have the same symbols aligned in a column of the t1/t2
		alignment;
		k1 has a symbol aligned to a gap in k2; that symbol in t1 is
		also aligned to a gap;
		k2 has a symbol aligned to a gap in k1; that symbol in t2 is
		also aligned to a gap.
</pre><p>Because scores for all possible pairs are calculated, the algorithm is of order (N^2)L for N sequences of length L; large sequence sets will take a while.</p><h2>OPTIONS</h2>
<p>Available options:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print short help and usage info.</dd> 
<dt><b>-c</b></dt> 
<dd>Only compare under marked #=CS consensus structure.</dd> 
<dt><b>--informat &lt;s&gt;</b></dt> 
<dd>Specify that both alignments are in format &lt;s&gt; (MSF, for instance).</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress verbose header (used in regression testing).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>afetch</b>(1), <b>alistat</b>(1), <b>compstruct</b>(1), <b>revcomp</b>(1), <b>seqsplit</b>(1), <b>seqstat</b>(1), <b>sfetch</b>(1), <b>shuffle</b>(1), <b>sindex</b>(1), <b>sreformat</b>(1), <b>stranslate</b>(1), <b>weight</b>(1).</p> <h2>AUTHOR</h2>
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
