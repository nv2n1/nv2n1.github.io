---
title: "glam2format(1)"
name: "glam2format"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glam2format/"
description: "glam2format – converts GLAM2 motifs to FASTA or MSF format"
---

<p>glam2format – converts GLAM2 motifs to FASTA or MSF format</p> <h2>SYNOPSIS</h2>
<p>glam2format [options] my_format my_motif.glam2</p><p>Formats: fasta, msf.</p><h2>DESCRIPTION</h2>
<p><b>glam2format</b> reads in a motif found by <b>glam2</b>, and writes it in a standard alignment format (FASTA-with-gaps or MSF). This enables the alignment to be passed to third-party software, including graphical visualization tools such as Kalignvu, Boxshade, and WebLogo. On the other hand, not all the motif information is preserved: in particular, the key positions are lost. Only the top motif in <b>glam2</b> output is converted.</p> <h2>OPTIONS (DEFAULT SETTINGS)</h2>
<p><b>-o</b></p>
<p>Output file (<i>stdout</i>).</p>
<p><b>-c</b></p>
<p>Make a compact alignment. By default, residues that are inserted between key positions are written as unaligned with each other. This best reflects <b>glam2</b>´s intention, but it can make the alignment large and full of gaps. With <i>-c</i>, inserted residues are written as arbitrarily aligned with each other, just as they appear in the <b>glam2</b> output.</p>
<p><b>-f</b></p>
<p>Sequence file to make a “global” alignment by adding flanking sequences from the original FASTA-format sequence file. The flanking sequences will be written as either unaligned with each other or arbitrarily aligned, depending on the <i>-c</i> option. The sequences should have unique names and their order should be unchanged.</p> <h2>SEE ALSO</h2>
<p><b>boxshade</b>(1), <b>glam2</b>(1), <b>glam2mask</b>(1), <b>glam2-purge</b>(1), <b>glam2scan</b>(1)</p>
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
