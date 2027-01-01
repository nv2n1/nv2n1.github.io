---
title: "gt-encseq-encode(1)"
name: "gt-encseq-encode"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-encseq-encode/"
description: "gt-encseq-encode – Encode sequence files (FASTA/FASTQ, GenBank, EMBL) efficiently."
---

<p>gt-encseq-encode – Encode sequence files (FASTA/FASTQ, GenBank, EMBL) efficiently.</p> <h2>SYNOPSIS</h2>
<pre><code>gt encseq encode sequence_file [sequence_file [sequence_file ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>-showstats</b> [<i>yes|no</i>]</p>
<p>show compression results (default: no)</p>
<p><b>-ssp</b> [<i>yes|no</i>]</p>
<p>output sequence separator positions to file (default: yes)</p>
<p><b>-des</b> [<i>yes|no</i>]</p>
<p>output sequence descriptions to file (default: yes)</p>
<p><b>-sds</b> [<i>yes|no</i>]</p>
<p>output sequence description separator positions to file (default: yes)</p>
<p><b>-md5</b> [<i>yes|no</i>]</p>
<p>output MD5 sums to file (default: yes)</p>
<p><b>-clipdesc</b> [<i>yes|no</i>]</p>
<p>clip descriptions after first whitespace (default: no)</p>
<p><b>-sat</b> [<i>string</i>]</p>
<p>specify kind of sequence representation by one of the keywords direct, bytecompress, eqlen, bit, uchar, ushort, uint32 (default: undefined)</p>
<p><b>-dna</b> [<i>yes|no</i>]</p>
<p>input is DNA sequence (default: no)</p>
<p><b>-protein</b> [<i>yes|no</i>]</p>
<p>input is protein sequence (default: no)</p>
<p><b>-plain</b> [<i>yes|no</i>]</p>
<p>process as plain text (default: no)</p>
<p><b>-dust</b> [<i>yes|no</i>]</p>
<p>mask low-complexity regions using the dust algorithm (default: no)</p>
<p><b>-dustwindow</b> [<i>value</i>]</p>
<p>windowsize for the dust algorithm (default: 64)</p>
<p><b>-dustthreshold</b> [<i>value</i>]</p>
<p>threshold for the dust algorithm (default: 2.000000)</p>
<p><b>-dustlink</b> [<i>value</i>]</p>
<p>Max. distance between regions masked by dust before merging. (default: 1)</p>
<p><b>-indexname</b> [<i>string</i>]</p>
<p>specify name for index to be generated (default: undefined)</p>
<p><b>-smap</b> [<i>string</i>]</p>
<p>specify file containing a symbol mapping (default: undefined)</p>
<p><b>-lossless</b> [<i>yes|no</i>]</p>
<p>allow lossless original sequence retrieval (default: no)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
