---
title: "dnapi.py(1)"
name: "dnapi-py"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnapi-py/"
description: "dnapi.py – Predict or evaluate 3'adapter sequence(s)"
---

<p>dnapi.py – Predict or evaluate 3'adapter sequence(s)</p> <h2>DESCRIPTION</h2>
<p>usage: dnapi.py [options] FASTQ</p>
<p>Predict or evaluate 3'adapter sequence(s)</p> <h3>positional arguments:</h3>
<dl> 
<dt>FASTQ</dt> 
<dd>including stdin or compressed file {zip,gz,tar,bz}</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl> <h3>adapter prediction parameters:</h3>
<dl> 
<dt><b>-k</b> [KMER_BEG:KMER_END:INCREMENT | KMER_LEN]</dt> 
<dd>range of kmers or a single kmer to predict 3'adapters (default: 9:11:2)</dd> 
<dt><b>-r</b> [RATIO_BEG:RATIO_END:INTCREMENT | RATIO]</dt> 
<dd>range of ratios or a single ratio to filter less abundant kmers (default: 1.2:1.4:0.1)</dd> 
<dt><b>--show-all</b></dt> 
<dd>show other candidates if any</dd>
</dl> <h3>exhaustive adapter search:</h3>
<dl> 
<dt><b>--map-command</b> COMMAND</dt> 
<dd>read mapping command to be tested</dd> 
<dt><b>--subsample-rate</b> FLOAT</dt> 
<dd>subsampling fraction of reads (default: 1.0)</dd> 
<dt><b>--output-dir</b> DIRECTORY</dt> 
<dd>output directory to write report and cleansed reads (default: ./dnapi_out)</dd> 
<dt><b>--no-output-files</b></dt> 
<dd>only display report and suppress output files</dd> 
<dt><b>--temp-dir</b> DIRECTORY</dt> 
<dd>place to make temporary directory (default: <i>/tmp</i>)</dd>
</dl> <h3>evaluation of candidate adapters:</h3>
<dl> 
<dt><b>--adapter-seq</b> SEQ [SEQ ...]</dt> 
<dd>list of 3'adapters for evaluation</dd>
</dl> <h3>adapter removal parameters:</h3>
<dl> 
<dt><b>--prefix-match</b> LENGTH</dt> 
<dd>3'adapter match length to trim (default: 7)</dd> 
<dt><b>--min-len</b> LENGTH</dt> 
<dd>minimum read length to keep for mapping (default: 16)</dd> 
<dt><b>--max-len</b> LENGTH</dt> 
<dd>maximum read length to keep for mapping (default: 36)</dd> 
<dt><b>--trim-5p</b> LENGTH</dt> 
<dd>trim specified number of bases from 5'ends after adapter removal (default: 0)</dd> 
<dt><b>--trim-3p</b> LENGTH</dt> 
<dd>trim specified number of bases from 3'ends after adapter removal (default: 0)</dd>
</dl>
<p>Report bug to: Junko Tsuji &lt;jnktsj@gmail.com&gt;</p> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
