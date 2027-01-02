---
title: "glam2scan(1)"
name: "glam2scan"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glam2scan/"
description: "glam2scan – finds a GLAM2 motif in a database"
---

<p>glam2scan – finds a GLAM2 motif in a database</p> <h2>SYNOPSIS</h2>
<p>glam2scan [options] alphabet my_motif.glam2 my_seqs.fa</p><p>An alphabet other than p or n is interpreted as the name of an alphabet file.</p><h2>DESCRIPTION</h2>
<p><b>glam2scan</b> finds matches, in a sequence database, to a motif discovered by <b>glam2</b>. Each match receives a score, indicating how well it fits the motif.</p> <h2>OPTIONS (DEFAULT SETTINGS)</h2>
<p><b>-h</b></p>
<p>Show all options and their default settings.</p>
<p><b>-o</b></p>
<p>Output file (<i>stdout</i>).</p>
<p><b>-n</b></p>
<p>Number of alignments to report (<i>25</i>).</p>
<p><b>-2</b></p>
<p>Examine both strands - forward and reverse complement.</p>
<p><b>-D</b></p>
<p>Deletion pseudocount (<i>0.1</i>).</p>
<p><b>-E</b></p>
<p>No-deletion pseudocount (<i>2.0</i>).</p>
<p><b>-I</b></p>
<p>Insertion pseudocount (<i>0.02</i>).</p>
<p><b>-J</b></p>
<p>No-insertion pseudocount (<i>1.0</i>).</p>
<p><b>-d</b></p>
<p>Dirichlet mixture file.</p> <h2>SEE ALSO</h2>
<p><b>glam2format</b>(1), <b>glam2mask</b>(1), <b>glam2-purge</b>(1), <b>glam2</b>(1)</p>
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
