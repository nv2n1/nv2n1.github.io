---
title: "art_SOLiD(1)"
name: "art_solid"
section: "1"
letter: "a"
url: "/docs/linux/man/1-art_solid/"
description: "art_SOLiD – Simulation of Applied Biosystems SOLiD Sequencing"
---

<p>art_SOLiD – Simulation of Applied Biosystems SOLiD Sequencing</p> <h2>DESCRIPTION</h2>
<p>ART is a set of simulation tools to generate synthetic next-generation sequencing reads. ART simulates sequencing reads by mimicking real sequencing process with empirical error models or quality profiles summarized from large recalibrated sequencing data.</p>
<p>art_SOLiD can be used for Simulation of Applied Biosystems SOLiD Sequencing.</p> <h2>USAGE</h2> <h3>SINGLE-END (F3 READ) SIMULATION</h3>
<p><b>art_SOLiD</b> [ options ] &lt;INPUT_SEQ_FILE&gt; &lt;OUTPUT_FILE_PREFIX&gt; &lt;LEN_READ&gt; &lt;FOLD_COVERAGE&gt;</p> <h3>MATE-PAIR READS (F3-R3 PAIR) SIMULATION</h3>
<p><b>art_SOLiD</b> [ options ] &lt;INPUT_SEQ_FILE&gt; &lt;OUTPUT_FILE_PREFIX&gt; &lt;LEN_READ&gt; &lt;FOLD_COVERAGE&gt; &lt;MEAN_FRAG_LEN&gt; &lt;STD_DEV&gt;</p> <h3>PAIRED-END READS (F3-F5 PAIR) SIMULATION</h3>
<p><b>art_SOLiD</b> [ options ] &lt;INPUT_SEQ_FILE&gt; &lt;OUTPUT_FILE_PREFIX&gt; &lt;LEN_READ_F3&gt; &lt;LEN_READ_F5&gt; &lt;FOLD_COVERAGE&gt; &lt;MEAN_FRAG_LEN&gt; &lt;STD_DEV&gt;</p> <h3>AMPLICON SEQUENCING SIMULATION</h3>
<p><b>art_SOLiD</b> [ options ] <b>-A</b> s &lt;INPUT_SEQ_FILE&gt; &lt;OUTPUT_FILE_PREFIX&gt; &lt;LEN_READ&gt; &lt;READS_PER_AMPLICON&gt;</p>
<p><b>art_SOLiD</b> [ options ] <b>-A</b> m &lt;INPUT_SEQ_FILE&gt; &lt;OUTPUT_FILE_PREFIX&gt; &lt;LEN_READ&gt; &lt;READ_PAIRS_PER_AMPLICON&gt;</p>
<p><b>art_SOLiD</b> [ options ] <b>-A</b> p &lt;INPUT_SEQ_FILE&gt; &lt;OUTPUT_FILE_PREFIX&gt; &lt;LEN_READ_F3&gt; &lt;LEN_READ_F5&gt; &lt;READ_PAIRS_PER_AMPLICON&gt;</p> <h2>OPTIONS</h2> <h3>MANDATORY OPTIONS</h3>
<dl> 
<dt>INPUT_SEQ_FILE - filename of DNA/RNA reference sequences in FASTA format</dt> 
 
<dt>OUTPUT_FILE_PREFIX - prefix or directory for all output read data files</dt> 
 
<dt>FOLD_COVERAGE - fold of read coverage over the reference sequences</dt> 
 
<dt>LEN_READ - length of F3/R3 reads</dt> 
 
<dt>LEN_READ_F3 - length of F3 reads for paired-end read simulation</dt> 
 
<dt>LEN_READ_F5 - length of F5 reads for paired-end read simulation</dt> 
 
<dt>READS_PER_AMPLICON - number of reads per amplicon</dt> 
 
<dt>READ_PAIRS_PER_AMPLICON - number of read pairs per amplicon</dt> 
 
<dt>MEAN_FRAG_LEN - mean DNA/RNA fragment size for matepair/paired-end read simulation</dt> 
 
<dt>STD_DEV - standard deviation of the DNA/RNA fragment sizes for matepair/paired-end read simulation</dt> 

</dl> <h3>OPTIONAL PARAMETERS</h3>
<dl> 
<dt><b>-A</b> specify the read type for amplicon sequencing simulation (s:single-end, m: matepair, p: paired-end)</dt> 
 
<dt><b>-M</b> indicate to use CIGAR 'M' instead of '=/X' for alignment match/mismatch</dt> 
 
<dt><b>-s</b> indicate to generate a SAM alignment file</dt> 
 
<dt><b>-r</b> specify the random seed for the simulation</dt> 
 
<dt><b>-f</b> specify the scale factor adjusting error rate (e.g., <b>-f</b> 0 for zero-error rate simulation)</dt> 
 
<dt><b>-p</b> specify user's own read profile for simulation</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>1) singl-end 25bp reads simulation at 10X coverage</dt> 

<dd>art_SOLiD <b>-s</b> seq_reference.fa ./outdir/single_dat 25 10</dd></dl>
<dl> 
<dt>2) singl-end 75bp reads simulation at 20X coverage with user's error profile</dt> 

<dd>art_SOLiD <b>-s</b> <b>-p</b> ../SOLiD_profiles/profile_pseudo ./seq_reference.fa ./dat_userProfile 75 20</dd></dl>
<dl> 
<dt>3) matepair 35bp (F3-R3) reads simulation at 20X coverage with DNA/RNA MEAN fragment size 2000bp and STD 50</dt> 

<dd>art_SOLiD <b>-s</b> seq_reference.fa ./outdir/matepair_dat 35 20 2000 50</dd></dl>
<dl> 
<dt>4) matepair reads simulation with a fixed random seed</dt> 

<dd>art_SOLiD <b>-r</b> 777 <b>-s</b> seq_reference.fa ./outdir/matepair_fs 50 10 1500 50</dd></dl>
<dl> 
<dt>5) paired-end reads (75bp F3, 35bp F5) simulation with the MEAN fragment size 250 and STD 10 at 20X coverage</dt> 

<dd>art_SOLiD <b>-s</b> seq_reference.fa ./outdir/paired_dat 75 35 50 250 10</dd></dl>
<dl> 
<dt>6) amplicon sequencing with 25bp single-end reads at 100 reads per amplicon</dt> 

<dd>art_SOLiD <b>-A</b> s <b>-s</b> amp_reference.fa ./outdir/amp_single 25 100</dd></dl>
<dl> 
<dt>7) amplicon sequencing with 50bp matepair reads at 80 read pairs per amplicon</dt> 

<dd>art_SOLiD <b>-A</b> m <b>-s</b> amp_reference.fa ./outdir/amp_matepair 50 80</dd></dl>
<dl> 
<dt>8) amplicon sequencing with paired-end reads (35bp F3, 25bp F5 reads) at 50 pairs per amplicon</dt> 

<dd>art_SOLiD <b>-A</b> p <b>-s</b> amp_reference.fa ./outdir/amp_pair 35 25 50</dd></dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
