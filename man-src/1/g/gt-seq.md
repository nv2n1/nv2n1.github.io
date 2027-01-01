---
title: "gt-seq(1)"
name: "gt-seq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-seq/"
description: "gt-seq – Parse the given sequence file(s) and construct the corresponding index files."
---

<p>gt-seq – Parse the given sequence file(s) and construct the corresponding index files.</p> <h2>SYNOPSIS</h2>
<pre><code>gt seq [option ...] sequence_file [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-recreate</b> [<i>yes|no</i>]</p>
<p>recreate index files, even if they exist already (default: no)</p>
<p><b>-showfasta</b> [<i>yes|no</i>]</p>
<p>show all sequences (in FASTA format) (default: no)</p>
<p><b>-showseqnum</b> [<i>value</i>]</p>
<p>show sequence with given number (sequences are counted from 1 unless -seqnum_from_0 is specified) (default: undefined)</p>
<p><b>-showseqlength</b> [<i>value</i>]</p>
<p>show length of sequence with given number (sequences are counted from 1 unless -seqnum_from_0 is specified) (default: undefined)</p>
<p><b>-showseqnum_inputfile</b> [<i>filename</i>]</p>
<p>show sequence with given numbers specified line by line in given file (sequences are counted from 1 unless -seqnum_from_0 is specified) (default: undefined)</p>
<p><b>-seqnum_from_0</b> [<i>yes|no</i>]</p>
<p>for options -showseqnum and -showseqnum_inputfile: count sequence numbers from 0 instead of 1 (default: no)</p>
<p><b>-gc-content</b> [<i>yes|no</i>]</p>
<p>print GC-content (for DNA files) (default: no)</p>
<p><b>-stat</b> [<i>yes|no</i>]</p>
<p>show sequence statistics (default: no)</p>
<p><b>-seqlengthdistri</b> [<i>yes|no</i>]</p>
<p>show sequence length distribution (default: no)</p>
<p><b>-width</b> [<i>value</i>]</p>
<p>set output width for FASTA sequence printing (0 disables formatting) (default: 0)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
