---
title: "gt-readjoiner-prefilter(1)"
name: "gt-readjoiner-prefilter"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-readjoiner-prefilter/"
description: "gt-readjoiner-prefilter – Remove contained and low-quality reads and encode read set in GtEncseq format."
---

<p>gt-readjoiner-prefilter – Remove contained and low-quality reads and encode read set in GtEncseq format.</p> <h2>SYNOPSIS</h2>
<pre><code>gt readjoiner prefilter [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-readset</b> [<i>string</i>]</p>
<p>specify the readset name default: filename of first input sequence_file</p>
<p><b>-db</b></p>
<p>specify a list of input libraries (Fasta/FastQ); for single-end libraries use the filename (which is not allowed to contain <i>:</i> symbols); for paired-end libraries with reads interleaved (f,r,f,r,...) in a single file use the notation &lt;filename&gt;:&lt;insertlength&gt;[,&lt;stdev&gt;] (stdev may be omitted); for paired-end with reads in two files (f, r) use the notation &lt;file_f&gt;:&lt;file_r&gt;:&lt;insertlength&gt;[,&lt;stdev&gt;]</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-q</b> [<i>yes|no</i>]</p>
<p>suppress standard output messages (default: no)</p>
<p><b>-des</b> [<i>yes|no</i>]</p>
<p>store Fasta IDs (or entire descriptionsif used together with -clipdes no) warning: increases the memory requirement (default: no)</p>
<p><b>-clipdes</b> [<i>yes|no</i>]</p>
<p>clip Fasta descriptions after first space set to false if you need entire descriptions (default: yes)</p>
<p><b>-memdes</b> [<i>yes|no</i>]</p>
<p>use memory storage for descriptions (default: use temporary disk storage)</p>
<p><b>-maxlow</b> [<i>value</i>]</p>
<p>maximal number of low-quality positions in a read default: infinite</p>
<p><b>-lowqual</b> [<i>value</i>]</p>
<p>maximal quality for a position to be considered low-quality (default: 3)</p>
<p><b>-phred64</b> [<i>yes|no</i>]</p>
<p>use phred64 scores for FastQ format (default: no)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
