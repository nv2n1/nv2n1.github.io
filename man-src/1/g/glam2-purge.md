---
title: "glam2-purge(1)"
name: "glam2-purge"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glam2-purge/"
description: "glam2-purge – Removes redundant sequences from a FASTA file"
---

<p>glam2-purge – Removes redundant sequences from a FASTA file</p> <h2>SYNOPSIS</h2>
<pre><code>glam2-purge file score [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>glam2-purge</b> is a modified version of Andrew Neuwald´s <b>purge</b> program that removes redundant sequences from a FASTA file. This is recommended in order to prevent highly similar sequences distorting the search for motifs. Purge works with either DNA or protein sequences and creates an output file such that no two sequences have a (gapless) local alignment score greater than a threshold specified by the user. The output file is named &lt;file&gt;.&lt;score&gt;. The alignment score is based on the BLOSUM62 matrix for proteins, and on a +5/-1 scoring scheme for DNA. Purge can also be used to mask tandem repeats. It uses the XNU program for this purpose.</p> <h2>OPTIONS</h2>
<p><b>-n</b></p>
<p>Sequences are DNA (default: protein).</p>
<p><b>-b</b></p>
<p>Use blast heuristic method (default for protein).</p>
<p><b>-e</b></p>
<p>Use an exhaustive method (default for DNA).</p>
<p><b>-q</b></p>
<p>Keep first sequence in the set.</p>
<p><b>-x</b></p>
<p>Use xnu to mask protein tandem repeats.</p> <h2>SEE ALSO</h2>
<p><b>glam2</b>(1), <b>glam2format</b>(1), <b>glam2mask</b>(1), <b>glam2scan</b>(1), <b>xnu</b>(1)</p>
<p>The full Hypertext documentation of GLAM2 is available online at <i>http://bioinformatics.org.au/glam2/</i> or on this computer in <i>/usr/share/doc/glam2/</i>.</p> <h2>REFERENCES</h2>
<p>Purge was written by Andy Neuwald and is described in more detail in Neuwald et al., &quot;Gibbs motif sampling: detection of bacterial outer membrane protein repeats&quot;, Protein Science, 4:1618–1632, 1995. Please cite it if you use Purge.</p>
<p>If you use GLAM2, please cite: MC Frith, NFW Saunders, B Kobe, TL Bailey (2008) Discovering sequence motifs with arbitrary insertions and deletions, PLoS Computational Biology (in press).</p> <h2>AUTHORS</h2>
<p><b>Andrew Neuwald</b></p>

<dl> 
 
<dd>Author of purge, renamed glam2-purge in Debian.</dd>
</dl>
<p><b>Martin Frith</b></p>

<dl> 
 
<dd>Modified purge to be ANSI standard C and improved the user interface.</dd>
</dl>
<p><b>Timothy Bailey</b></p>

<dl> 
 
<dd>Modified purge to be ANSI standard C and improved the user interface.</dd>
</dl>
<p><b>Charles Plessy</b> &lt;plessy@debian.org&gt;</p>

<dl> 
 
<dd>Formatted this manpage in DocBook XML for the Debian distribution.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>The source code and the documentation of Purge and GLAM2 are released in the public domain.</p>
