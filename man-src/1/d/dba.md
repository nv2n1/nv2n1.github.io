---
title: "dba(1)"
name: "dba"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dba/"
description: "dba – characterising shared regulatory regions of genomic DNA"
---

<p>dba – characterising shared regulatory regions of genomic DNA</p> <h2>SYNOPSIS</h2>
<pre><code>dba [options ... ] { seq1 seq2 }</code></pre><h2>DESCRIPTION</h2>
<p>dba - standing for Dna Block Aligner, was developed by Niclas Jareborg, Richard Durbin and Ewan Birney for characterising shared regulatory regions of genomic DNA, either in upstream regions or introns of genes</p>
<p>The idea was that in these regions there would a series of shared motifs, perhaps with one or two insertions or deletions but between motifs there would be any length of sequence.</p>
<p>The subsquent model was a 3 state model which was log-odd'd ratio to a null model of their being no examples of a motif in the two sequences.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> <b>-help</b> </dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v</b> <b>-version</b> </dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dnal (1), estwise (1), estwisedb (1), genewise (1), genewisedb (1), genomewise (1), promoterwise (1), psw (1), pswdb (1), scanwise (1), scanwise_server (1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Philipp Benner mail@philipp-benner.de for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
