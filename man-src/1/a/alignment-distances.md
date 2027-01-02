---
title: "alignment-distances(1)"
name: "alignment-distances"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignment-distances/"
description: "alignment-distances – Compute distances between alignments."
---

<p><b>alignment-distances</b> - Compute distances between alignments.</p> <h2>SYNOPSIS</h2>
<pre><code>alignment-distances analysis alignments-file1 [alignments-file2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Compute distances between alignments.</p> <h2>INPUT OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Produce help message</dd> 
<dt><b>-s</b> <i>arg</i> (=0), <b>–skip</b> <i>arg</i> (=0)</dt> 
<dd>Number of alignment samples to skip.</dd> 
<dt><b>-m</b> <i>arg</i> (=1000), <b>–max</b> <i>arg</i> (=1000)</dt> 
<dd>Maximum number of alignments to analyze.</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd> 
<dt><b>–alphabet</b> <i>arg</i></dt> 
<dd>Specify the alphabet: DNA, RNA, Amino-Acids, Amino-Acids+stop, Triplets, Codons, or Codons+stop.</dd>
</dl> <h2>ANALYSIS OPTIONS:</h2>
<dl> 
<dt><b>–distances</b> <i>arg</i></dt> 
<dd>(=splits:splits2:nonrecall:inaccuracy) Colon-separated list of distances.</dd> 
<dt><b>–analysis</b> <i>arg</i></dt> 
<dd>Analysis: score, AxA, NxN, compare, median, distances</dd> 
<dt><b>–CI</b> <i>arg</i> (=0.94999999999999996)</dt> 
<dd>Confidence interval size.</dd> 
<dt><b>–mean</b></dt> 
<dd>Show mean and standard deviation</dd> 
<dt><b>–median</b></dt> 
<dd>Show median and confidence interval</dd> 
<dt><b>–minmax</b></dt> 
<dd>Show minimum and maximum distances</dd>
</dl> <h2>EXAMPLES:</h2>
<p>Compute distances from true.fasta to each in As.fasta:</p>
<dl> 
 
<dd> <pre>% alignment-distances score true.fasta As.fasta
    </pre> </dd>
</dl>
<p>Compute distance matrix between all pairs of alignments in all files:</p>
<dl> 
 
<dd> <pre>% alignment-distances AxA file1.fasta ... fileN.fasta
    </pre> </dd>
</dl>
<p>Compute all NxN pairwise alignment accuracies, averaged over As:</p>
<dl> 
 
<dd> <pre>% alignment-distances NxN true.fasta As.fasta
    </pre> </dd>
</dl>
<p>Find alignment with smallest average distance to other alignments:</p>
<dl> 
 
<dd> <pre>% alignment-distances median As.fasta A.fasta
    </pre> </dd>
</dl>
<p>Compare the distances with-in and between the two groups:</p>
<dl> 
 
<dd> <pre>% alignment-distances compare A-dist1.fasta A-dist2.fasta
    </pre> </dd>
</dl>
<p>Report distribution of average distance to other alignments:</p>
<dl> 
 
<dd> <pre>% alignment-distances distances As.fasta A.fasta
    </pre> </dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
