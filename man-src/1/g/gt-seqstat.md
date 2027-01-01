---
title: "gt-seqstat(1)"
name: "gt-seqstat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-seqstat/"
description: "gt-seqstat – Calculate statistics for fasta file(s)."
---

<p>gt-seqstat – Calculate statistics for fasta file(s).</p> <h2>SYNOPSIS</h2>
<pre><code>gt seqstat [options] file [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-distlen</b> [<i>yes|no</i>]</p>
<p>show distribution of sequence length (default: no)</p>
<p><b>-b</b> [<i>value</i>]</p>
<p>bucket size for distlen option (default: 100)</p>
<p><b>-binary</b> [<i>yes|no</i>]</p>
<p>use a binary format for distlen output output filename: &lt;first_input_filename&gt;.distlen bucketsize: 1 (default: no)</p>
<p><b>-contigs</b> [<i>yes|no</i>]</p>
<p>summary of contigs set statistics (default: yes)</p>
<p><b>-nstats</b></p>
<p>list of N-values to calculate statistics for, terminated by <i>--</i>; if none given, N50 and N80 will be calculated</p>
<p><b>-astretch</b> [<i>yes|no</i>]</p>
<p>show distribution of A-substrings (default: no)</p>
<p><b>-genome</b> [<i>value</i>]</p>
<p>set genome length for NG50/NG80 calculation (default: 0)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
