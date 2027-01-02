---
title: "glam2mask(1)"
name: "glam2mask"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glam2mask/"
description: "glam2mask – masks a GLAM2 motif in sequences"
---

<p>glam2mask – masks a GLAM2 motif in sequences</p> <h2>SYNOPSIS</h2>
<pre><code>glam2mask [options] my_motif.glam2 my_seqs.fa</code></pre><h2>DESCRIPTION</h2>
<p><b>glam2mask</b> masks a <b>glam2</b> motif out of sequences, so that weaker motifs can be found. Masking replaces residues aligned to key positions with the symbol ´x´. By alternately applying <b>glam2</b> and <b>glam2mask</b> several times, it is possible to find the strongest, second-strongest, third-strongest, etc. motifs in a set of sequences.</p> <h2>OPTIONS (DEFAULT SETTINGS)</h2>
<p><b>-o</b></p>
<p>Output file (<i>stdout</i>).</p>
<p><b>-x</b></p>
<p>Mask character (<i>x</i>).</p> <h2>SEE ALSO</h2>
<p><b>glam2format</b>(1), <b>glam2</b>(1), <b>glam2-purge</b>(1), <b>glam2scan</b>(1)</p>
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
