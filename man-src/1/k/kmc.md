---
title: "kmc(1)"
name: "kmc"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kmc/"
description: "kmc – count kmers in genomic sequences"
---

<p>kmc – count kmers in genomic sequences</p> <h2>DESCRIPTION</h2>
<p>KMC—K-mer Counter is a utility designed for counting k-mers (sequences of consecutive k symbols) in a set of reads from genome sequencing projects.</p>
 <h2>SYNOPSIS</h2>
<p>kmc [options] &lt;input_file_name&gt; &lt;output_file_name&gt; &lt;working_directory&gt;</p><p>kmc [options] &lt;@input_file_names&gt; &lt;output_file_name&gt; &lt;working_directory&gt;</p><h2>OPTIONS</h2>
<p><b>-v</b> - verbose mode (shows all parameter settings); default: false</p>
<p><b>-k</b>&lt;len&gt; - k-mer length (k from 1 to 256; default: 25)</p>
<p><b>-m</b>&lt;size&gt; - max amount of RAM in GB (from 1 to 1024); default: 12</p>
<p><b>-sm</b> - use strict memory mode (memory limit from <b>-m</b>&lt;n&gt; switch will not be exceeded)</p>
<p><b>-hc</b> - count homopolymer compressed k-mers (approximate and experimental)</p>
<p><b>-p</b>&lt;par&gt; - signature length (5, 6, 7, 8, 9, 10, 11); default: 9</p>
<p><b>-f</b>&lt;a/q/m/bam/kmc&gt; - input in FASTA format (<b>-fa</b>), FASTQ format (<b>-fq</b>), multi FASTA (<b>-fm</b>) or BAM (<b>-fbam</b>) or KMC(<b>-fkmc</b>); default: FASTQ</p>
<p><b>-ci</b>&lt;value&gt; - exclude k-mers occurring less than &lt;value&gt; times (default: 2)</p>
<p><b>-cs</b>&lt;value&gt; - maximal value of a counter (default: 255)</p>
<p><b>-cx</b>&lt;value&gt; - exclude k-mers occurring more of than &lt;value&gt; times (default: 1e9)</p>
<p><b>-b</b> - turn off transformation of k-mers into canonical form</p>
<p><b>-r</b> - turn on RAM-only mode</p>
<p><b>-n</b>&lt;value&gt; - number of bins</p>
<p><b>-t</b>&lt;value&gt; - total number of threads (default: no. of CPU cores)</p>
<p><b>-sf</b>&lt;value&gt; - number of FASTQ reading threads</p>
<p><b>-sp</b>&lt;value&gt; - number of splitting threads</p>
<p><b>-sr</b>&lt;value&gt; - number of threads for 2nd stage</p>
<p><b>-j</b>&lt;file_name&gt; - file name with execution summary in JSON format</p>
<p><b>-w</b> - without output</p>
<p><b>-o</b>&lt;kmc/kff&gt; - output in KMC of KFF format; default: KMC</p>
<p><b>-hp</b> - hide percentage progress (default: false)</p>
<p><b>-e</b> - only estimate histogram of k-mers occurrences instead of exact k-mer counting</p>
<p><b>--opt-out-size</b> - optimize output database size (may increase running time)</p> <h2>EXAMPLES</h2>
<p>kmc <b>-k27</b> <b>-m24</b> NA19238.fastq NA.res /data/kmc_tmp_dir/</p>
<p>kmc <b>-k27</b> <b>-m24</b> @files.lst NA.res /data/kmc_tmp_dir/</p> <h2>AUTHOR</h2>
<p>kmc was originally written by:</p>
<p>Sebastian Deorowicz (sebastian.deorowicz@polsl.pl)</p>
<p>Marek Kokot</p>
<p>Szymon Grabowski</p>
<p>Agnieszka Debudaj-Grabysz</p>
 <h2>COPYING</h2>
<p>KMC is a free software distributed under GNU GPL3 licence for academic, research, and commercial use.</p>
