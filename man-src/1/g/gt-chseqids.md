---
title: "gt-chseqids(1)"
name: "gt-chseqids"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-chseqids/"
description: "gt-chseqids – Change sequence ids by the mapping given in a mapping file."
---

<p>gt-chseqids – Change sequence ids by the mapping given in a mapping file.</p> <h2>SYNOPSIS</h2>
<pre><code>gt chseqids [option ...] mapping_file [GFF3_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>-sort</b> [<i>yes|no</i>]</p>
<p>sort the GFF3 features after changing the sequence ids (memory consumption is proportional to the input file size) (default: no)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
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
<p>display version information and exit</p>
<p>File format for mapping_file:</p>
<p>The supplied mapping file defines a mapping table named “chseqids”. It maps the sequence-region entries given in the GFF3_file to other names. It can be defined as follows:</p>
 <pre>chseqids = {
  chr1  = &quot;seq1&quot;,
  chr2  = &quot;seq2&quot;
}</pre> <p>When this example is used, all sequence ids “chr1” will be changed to “seq1” and all sequence ids “chr2” to “seq2”.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
