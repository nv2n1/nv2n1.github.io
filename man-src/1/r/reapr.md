---
title: "reapr(1)"
name: "reapr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reapr/"
description: "reapr – universal tool for genome assembly evaluation"
---

<p>reapr – universal tool for genome assembly evaluation</p> <h2>SYNOPSIS</h2>
<pre><code>reapr &lt;task&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>reapr is the main executable for the <b>REAPR</b> software. The actual functionality is provided by the subtools (*tasks'):</p> <h3>Common tasks</h3>
<p><b>facheck</b></p>
<p>checks IDs in fasta file</p>
<p><b>smaltmap</b></p>
<p>map read pairs using SMALT: makes a BAM file to be used as input to the pipeline</p>
<p><b>perfectmap</b></p>
<p>make perfect uniquely mapping plot files</p>
<p><b>pipeline</b></p>
<p>runs the REAPR pipeline, using an assembly and mapped reads as input, and optionally results of perfectmap. (It runs facheck, preprocess, stats, fcdrate, score, summary and break)</p>
<p><b>plots</b></p>
<p>makes Artemis plot files for a given contig, using results from stats (and optionally results from score)</p>
<p><b>seqrename</b></p>
<p>renames all sequences in a BAM file: use this if you already mapped your reads but then found facheck failed - saves remapping the reads so that pipeline can be run</p> <h3>Advanced tasks</h3>
<p><b>preprocess</b></p>
<p>preprocess files: necessary for running stats</p>
<p><b>stats</b></p>
<p>generates stats from a BAM file</p>
<p><b>fcdrate</b></p>
<p>estimates FCD cutoff for score, using results from stats</p>
<p><b>score</b></p>
<p>calculates scores and assembly errors, using results from stats</p>
<p><b>summary</b></p>
<p>make summary stats file, using results from score</p>
<p><b>break</b></p>
<p>makes broken assembly, using results from score</p>
<p><b>gapresize</b></p>
<p>experimental, calculates gap sizes based on read mapping</p>
<p><b>perfectfrombam</b></p>
<p>generate perfect mapping plots from a bam file (alternative to using perfectmap for large genomes)</p> <h2>SEE ALSO</h2>
<p>reapr-facheck(1), reapr-smaltmap(1), reapr-perfectmap(1), reapr-pipeline(1), reapr-plots(1), reapr-seqrename(1), reapr-preprocess(1), reapr-stats(1), reapr-fcdrate(1), reapr-score(1), reapr-summary(1), reapr-break(1), reapr-gapresize(1), reapr-perfectfrombam(1)</p>
