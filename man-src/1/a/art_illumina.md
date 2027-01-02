---
title: "art_illumina(1)"
name: "art_illumina"
section: "1"
letter: "a"
url: "/docs/linux/man/1-art_illumina/"
description: "art_illumina – Simulation of Illumina sequencers"
---

<p>art_illumina – Simulation of Illumina sequencers</p> <h2>DESCRIPTION</h2>
<p>ART is a set of simulation tools to generate synthetic next-generation sequencing reads. ART simulates sequencing reads by mimicking real sequencing process with empirical error models or quality profiles summarized from large recalibrated sequencing data.</p>
<p>art_illumina can be used for Simulation of Illumina sequencers</p> <h2>USAGE</h2>
<p><b>art_illumina</b> [options] <b>-sam</b> <b>-i</b> &lt;seq_ref_file&gt; <b>-l</b> &lt;read_length&gt; <b>-f</b> &lt;fold_coverage&gt; <b>-ss</b> &lt;sequencing_system&gt; <b>-o</b> &lt;outfile_prefix&gt;</p>
<p><b>art_illumina</b> [options] <b>-sam</b> <b>-i</b> &lt;seq_ref_file&gt; <b>-l</b> &lt;read_length&gt; <b>-f</b> &lt;fold_coverage&gt; <b>-o</b> &lt;outfile_prefix&gt;</p>
<p><b>art_illumina</b> [options] <b>-sam</b> <b>-i</b> &lt;seq_ref_file&gt; <b>-l</b> &lt;read_length&gt; <b>-c</b> &lt;total_num_reads&gt; <b>-o</b> &lt;outfile_prefix&gt;</p>
<p><b>art_illumina</b> [options] <b>-sam</b> <b>-i</b> &lt;seq_ref_file&gt; <b>-l</b> &lt;read_length&gt; <b>-f</b> &lt;fold_coverage&gt; <b>-m</b> &lt;mean_fragsize&gt; <b>-s</b> &lt;std_fragsize&gt; <b>-o</b> &lt;outfile_prefix&gt;</p>
<p><b>art_illumina</b> [options] <b>-sam</b> <b>-i</b> &lt;seq_ref_file&gt; <b>-l</b> &lt;read_length&gt; <b>-c</b> &lt;total_num_reads&gt; <b>-m</b> &lt;mean_fragsize&gt; <b>-s</b> &lt;std_fragsize&gt; <b>-o</b> &lt;outfile_prefix&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1</b> <b>--qprof1</b></dt> 
<dd>the first-read quality profile</dd> 
<dt><b>-2</b> <b>--qprof2</b></dt> 
<dd>the second-read quality profile</dd>
</dl>
<p><b>-amp</b> <b>--amplicon</b> amplicon sequencing simulation</p>
<dl> 
<dt><b>-c</b> <b>--rcount</b></dt> 
<dd>total number of reads/read pairs to be generated [per amplicon if for amplicon simulation](not be used together with <b>-f</b>/--fcov)</dd> 
<dt><b>-d</b> <b>--id</b></dt> 
<dd>the prefix identification tag for read ID</dd> 
<dt><b>-ef</b> <b>--errfree</b></dt> 
<dd>indicate to generate the zero sequencing errors SAM file as well the regular one</dd>
<dd>NOTE: the reads in the zero-error SAM file have the same alignment positions as those in the regular SAM file, but have no sequencing errors</dd></dl>
<dl> 
<dt><b>-f</b> <b>--fcov</b></dt> 
<dd>the fold of read coverage to be simulated or number of reads/read pairs generated for each amplicon</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>print out usage information</dd> 
<dt><b>-i</b> <b>--in</b></dt> 
<dd>the filename of input DNA/RNA reference</dd> 
<dt><b>-ir</b> <b>--insRate</b></dt> 
<dd>the first-read insertion rate (default: 0.00009)</dd>
</dl>
<p><b>-ir2</b> <b>--insRate2</b> the second-read insertion rate (default: 0.00015)</p>
<dl> 
<dt><b>-dr</b> <b>--delRate</b></dt> 
<dd>the first-read deletion rate (default: 0.00011)</dd>
</dl>
<p><b>-dr2</b> <b>--delRate2</b> the second-read deletion rate (default: 0.00023)</p>
<dl> 
<dt><b>-l</b> <b>--len</b></dt> 
<dd>the length of reads to be simulated</dd> 
<dt><b>-m</b> <b>--mflen</b></dt> 
<dd>the mean size of DNA/RNA fragments for paired-end simulations</dd>
</dl>
<p><b>-mp</b> <b>--matepair</b> indicate a mate-pair read simulation</p>
<dl> 
<dt><b>-nf</b> <b>--maskN</b></dt> 
<dd>the cutoff frequency of 'N' in a window size of the read length for masking genomic regions</dd>
<dd>NOTE: default: '-nf 1' to mask all regions with 'N'. Use '-nf 0' to turn off masking</dd></dl>
<dl> 
<dt><b>-na</b> <b>--noALN</b></dt> 
<dd>do not output ALN alignment file</dd> 
<dt><b>-o</b> <b>--out</b></dt> 
<dd>the prefix of output filename</dd> 
<dt><b>-p</b> <b>--paired</b></dt> 
<dd>indicate a paired-end read simulation or to generate reads from both ends of amplicons</dd>
<dd>NOTE: art will automatically switch to a mate-pair simulation if the given mean fragment size &gt;= 2000</dd></dl>
<dl> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>turn off end of run summary</dd> 
<dt><b>-qs</b> <b>--qShift</b></dt> 
<dd>the amount to shift every first-read quality score by</dd> 
<dt><b>-qs2</b> <b>--qShift2</b></dt> 
<dd>the amount to shift every second-read quality score by</dd>
<dd>NOTE: For <b>-qs</b>/-qs2 option, a positive number will shift up quality scores (the max is 93) that reduce substitution sequencing errors and a negative number will shift down quality scores that increase sequencing errors. If shifting scores by x, the error rate will be 1/(10^(x/10)) of the default profile.</dd></dl>
<dl> 
<dt><b>-rs</b> <b>--rndSeed</b></dt> 
<dd>the seed for random number generator (default: system time in second)</dd>
<dd>NOTE: using a fixed seed to generate two identical datasets from different runs</dd></dl>
<dl> 
<dt><b>-s</b> <b>--sdev</b></dt> 
<dd>the standard deviation of DNA/RNA fragment size for paired-end simulations.</dd> 
<dt><b>-sam</b> <b>--samout</b></dt> 
<dd>indicate to generate SAM alignment file</dd> 
<dt><b>-sp</b> <b>--sepProf</b></dt> 
<dd>indicate to use separate quality profiles for different bases (ATGC)</dd> 
<dt><b>-ss</b> <b>--seqSys</b></dt> 
<dd>The name of Illumina sequencing system of the built-in profile used for simulation</dd>
<dd>NOTE: sequencing system id names are:</dd></dl>
<dl> 
<dt>GA1 - Genome Analyzer I, GA2 - Genome Analyzer II</dt> 
 
<dt>HS10 - HiSeq 1000, HS20 - HiSeq 2000, HS25 - HiSeq 2500, MS - MiSeq</dt> 
 
<dt><b>-M</b> <b>--cigarM</b></dt> 
<dd>indicate to use CIGAR 'M' instead of '=/X' for alignment match/mismatch</dd>
</dl> <h2>NOTES</h2>
<p>* ART by default selects a built-in quality score profile according to the read length specified for the run.</p>
<p>* For single-end simulation, ART requires input sequence file, outputfile prefix, read length, and read count/fold coverage.</p>
<p>* For paired-end simulation (except for amplicon sequencing), ART also requires the parameter values of</p>
<dl> 
 
<dd>the mean and standard deviation of DNA/RNA fragment lengths</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>1) single-end read simulation</dt> 

<dd>art_illumina <b>-sam</b> <b>-i</b> reference.fa <b>-l</b> 150 <b>-ss</b> HS25 <b>-f</b> 10 <b>-o</b> single_dat</dd></dl>
<dl> 
<dt>2) paired-end read simulation</dt> 

<dd>art_illumina <b>-sam</b> <b>-i</b> reference.fa <b>-p</b> <b>-l</b> 150 <b>-ss</b> HS25 <b>-f</b> 20 <b>-m</b> 200 <b>-s</b> 10 <b>-o</b> paired_dat</dd></dl>
<dl> 
<dt>3) mate-pair read simulation</dt> 

<dd>art_illumina <b>-sam</b> <b>-i</b> reference.fa <b>-mp</b> <b>-l</b> 50 <b>-f</b> 20 <b>-m</b> 2500 <b>-s</b> 50 <b>-o</b> matepair_dat</dd></dl>
<dl> 
<dt>4) amplicon sequencing simulation with 5' end single-end reads</dt> 

<dd>art_illumina <b>-amp</b> <b>-sam</b> <b>-na</b> <b>-i</b> amp_reference.fa <b>-l</b> 50 <b>-f</b> 10 <b>-o</b> amplicon_5end_dat</dd></dl>
<dl> 
<dt>5) amplicon sequencing simulation with paired-end reads</dt> 

<dd>art_illumina <b>-amp</b> <b>-p</b> <b>-sam</b> <b>-na</b> <b>-i</b> amp_reference.fa <b>-l</b> 50 <b>-f</b> 10 <b>-o</b> amplicon_pair_dat</dd></dl>
<dl> 
<dt>6) amplicon sequencing simulation with matepair reads</dt> 

<dd>art_illumina <b>-amp</b> <b>-mp</b> <b>-sam</b> <b>-na</b> <b>-i</b> amp_reference.fa <b>-l</b> 50 <b>-f</b> 10 <b>-o</b> amplicon_mate_dat</dd></dl>
<dl> 
<dt>7) generate an extra SAM file with zero-sequencing errors for a paired-end read simulation</dt> 

<dd>art_illumina <b>-ef</b> <b>-i</b> reference.fa <b>-p</b> <b>-l</b> 50 <b>-f</b> 20 <b>-m</b> 200 <b>-s</b> 10 <b>-o</b> paired_twosam_dat</dd></dl>
<dl> 
<dt>8) reduce the substitution error rate to one 10th of the default profile</dt> 

<dd>art_illumina <b>-i</b> reference.fa <b>-qs</b> 10 <b>-qs2</b> 10 <b>-l</b> 50 <b>-f</b> 10 <b>-p</b> <b>-m</b> 500 <b>-s</b> 10 <b>-sam</b> <b>-o</b> reduce_error</dd></dl>
<dl> 
<dt>9) turn off the masking of genomic regions with unknown nucleotides 'N'</dt> 

<dd>art_illumina <b>-nf</b> 0 <b>-sam</b> <b>-i</b> reference.fa <b>-p</b> <b>-l</b> 50 <b>-f</b> 20 <b>-m</b> 200 <b>-s</b> 10 <b>-o</b> paired_nomask</dd></dl>
<dl> 
<dt>10) masking genomic regions with &gt;=5 'N's within the read length 50</dt> 

<dd>art_illumina <b>-nf</b> 5 <b>-sam</b> <b>-i</b> reference.fa <b>-p</b> <b>-l</b> 50 <b>-f</b> 20 <b>-m</b> 200 <b>-s</b> 10 <b>-o</b> paired_maskN5</dd></dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
