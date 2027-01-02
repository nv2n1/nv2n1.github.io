---
title: "glam2(1)"
name: "glam2"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glam2/"
description: "glam2 – Gapped Local Alignment of Motifs"
---

<p>glam2 – Gapped Local Alignment of Motifs</p> <h2>SYNOPSIS</h2>
<p>glam2 [options] alphabet my_seqs.fa</p><p>An alphabet other than p or n is interpreted as the name of an alphabet file.</p><h2>DESCRIPTION</h2>
<p>GLAM2 is a software package for finding motifs in sequences, typically amino-acid or nucleotide sequences. A motif is a re-occurring sequence pattern: typical examples are the TATA box and the CAAX prenylation motif. The main innovation of GLAM2 is that it allows insertions and deletions in motifs.</p> <h2>OPTIONS (DEFAULT SETTINGS)</h2>
<p><b>-h</b></p>
<p>Show all options and their default settings.</p>
<p><b>-o</b></p>
<p>Output file (<i>stdout</i>).</p>
<p><b>-r</b></p>
<p>Number of alignment runs (<i>10</i>).</p>
<p><b>-n</b></p>
<p>End each run after this many iterations without improvement (<i>10000</i>).</p>
<p><b>-2</b></p>
<p>Examine both strands - forward and reverse complement.</p>
<p><b>-z</b></p>
<p>Minimum number of sequences in the alignment (<i>2</i>).</p>
<p><b>-a</b></p>
<p>Minimum number of aligned columns (<i>2</i>).</p>
<p><b>-b</b></p>
<p>Maximum number of aligned columns (<i>50</i>).</p>
<p><b>-w</b></p>
<p>Initial number of aligned columns (<i>20</i>).</p>
<p><b>-d</b></p>
<p>Dirichlet mixture file.</p>
<p><b>-D</b></p>
<p>Deletion pseudocount (<i>0.1</i>).</p>
<p><b>-E</b></p>
<p>No-deletion pseudocount (<i>2.0</i>).</p>
<p><b>-I</b></p>
<p>Insertion pseudocount (<i>0.02</i>).</p>
<p><b>-J</b></p>
<p>No-insertion pseudocount (<i>1.0</i>).</p>
<p><b>-q</b></p>
<p>Weight for generic versus sequence-set-specific residue abundances (<i>1e+99</i>).</p>
<p><b>-t</b></p>
<p>Initial temperature (<i>1.2</i>).</p>
<p><b>-c</b></p>
<p>Cooling factor per n iterations (<i>1.44</i>).</p>
<p><b>-u</b></p>
<p>Temperature lower bound (<i>0.1</i>).</p>
<p><b>-p</b></p>
<p>Print progress information at each iteration.</p>
<p><b>-m</b></p>
<p>Column-sampling moves per site-sampling move (<i>1.0</i>).</p>
<p><b>-x</b></p>
<p>Site sampling algorithm: <i>0</i>=FAST <i>1</i>=SLOW <i>2</i>=FFT (<i>0</i>).</p>
<p><b>-s</b></p>
<p>Seed for pseudo-random numbers (<i>1</i>).</p> <h2>SEE ALSO</h2>
<p><b>glam2format</b>(1), <b>glam2mask</b>(1), <b>glam2-purge</b>(1), <b>glam2scan</b>(1)</p>
<p>The full Hypertext documentation of GLAM2 is available online at <i>http://bioinformatics.org.au/glam2/</i> or on this computer in <i>/usr/share/doc/glam2/</i>.</p> <h2>REFERENCE</h2>
<p>If you use GLAM2, please cite: MC Frith, NFW Saunders, B Kobe, TL Bailey (2008) Discovering sequence motifs with arbitrary insertions and deletions, PLoS Computational Biology (in press).</p> <h2>AUTHORS</h2>
<p><b>Martin Frith</b></p>

<dl> 
 
<dd>Author of GLAM2.</dd>
</dl>
<p><b>Timothy Bailey</b></p>

<dl> 
 
<dd>Author of GLAM2.</dd>
</dl>
<p><b>Charles Plessy</b> &lt;plessy@debian.org&gt;</p>

<dl> 
 
<dd>Formatted this manpage in DocBook XML for the Debian distribution.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>The source code and the documentation of GLAM2 are released in the public domain.</p>
