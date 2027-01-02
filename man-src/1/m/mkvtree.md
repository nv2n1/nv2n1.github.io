---
title: "mkvtree(1)"
name: "mkvtree"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkvtree/"
description: "mkvtree – construct index for sequence"
---

<p>mkvtree – construct index for sequence</p> <h2>SYNOPSIS</h2>
<pre><code>mkvtree [options]</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>mkvtree</b> constructs an index for a given set of sequences. These are given as a list of input files. The sequences are referred to as database sequences. They can be over any given alphabet. The alphabet can be the DNA alphabet, or the protein alphabet, or any other alphabet consisting of printable characters. An alphabet is specified by a file storing a symbol mapping. The index consists of several files, the index files. Each such file stores a different table. The user specifies which tables (i.e. which part of the index) is written to a file, using one of eight output options, or a single option specifying that all tables are written to file.</p>
<p>We support the following formats for the input files. They are recognized according to the first non-whitespace symbol in the file.</p>

<p>•multiple FASTA format: If the file begins with the symbol &quot;&gt;&quot;, then this file is considered to be a file in multiple FASTA format (i.e. it contains one or more sequences). Each line starting with the symbol &quot;&gt;&quot; contains the description of the sequence following it. Each line not starting with the symbol &quot;&gt;&quot; contains the sequence. Empty lines are allowed and ignored when reading the input.</p>

<p>•multiple EMBL/SWISSPROT format: If the file begins with the string &quot;ID&quot;, then this file is considered to be a file in multiple EMBL format (i.e. containing one or more sequences, each in EMBL format). The information contained in the &quot;ID&quot; and &quot;DE&quot; lines is taken as the description of the corresponding sequence. The EMBL format is identical to the SWISSPROT format (w.r.t. the information we need to extract from such entries). So one can also use files in multiple SWISSPROT format as input.</p>

<p>•multiple GENBANK format: If the file begins with the string &quot;LOCUS&quot;, then this file is considered to be a file in multiple GENBANK format (i.e. containing one or more entries in GENBANK format). The information contained in the &quot;LOCUS&quot; and the &quot;DEFINITION&quot; lines is taken as the description of the corresponding sequence.</p>

<p>•plain format: If the file does not begin with the symbol &quot;&gt;&quot; or the strings &quot;ID&quot; or &quot;LOCUS&quot;, then the file is taken verbatim. That is, the entire file is considered to be the input sequence (whitespaces are not ignored).</p>
<p>There is no special option necessary to tell the program the sequence format. It automatically detects the appropriate format, according to the rules given above. If none of the above rules apply, then the program cannot recognize the input format and exits with error code 1. In such a case please check you input files for if they are conform with the input formats above. Another good solution is to use a more versatile sequence format transformation programs (e.g. <b>readseq</b>) to first generate multiple FASTA files and then feed this into <b>mkvtree</b>.</p>
<p>Today many files containing sequence files are provided compressed by the program <b>gzip</b>. To simplify the use of these files, <b>mkvtree</b> also accepts gzipped input files. These files must have the ending &quot;.gz&quot;. The gzipped formatted files are gunzipped internally and then processed as any other file.</p> <h2>OPTIONS</h2>
<p><b>-db</b> &lt;file&gt;</p>
<p>Specify database files (mandatory).</p>
<p><b>-smap</b> &lt;file&gt;</p>
<p>Specify file containing a symbol mapping. This describes the grouping of symbols. It is possible to set the environment variable MKVTREESMAPDIR to the path where these files can be found.</p>
<p><b>-dna</b></p>
<p>Input is DNA sequence.</p>
<p><b>-protein</b></p>
<p>Input is Protein sequence.</p>
<p><b>-indexname</b> &lt;string&gt;</p>
<p>Specify name for index to be generated.</p>
<p><b>-pl</b> &lt;length&gt;</p>
<p>Specify prefix length for bucket sort. Recommendation: use without argument; then a reasonable prefix length is automatically determined.</p>
<p><b>-tis</b></p>
<p>Output transformed input sequences (tistab) to file.</p>
<p><b>-ois</b></p>
<p>Output original input sequences (oistab) to file.</p>
<p><b>-suf</b></p>
<p>Output suffix array (suftab) to file.</p>
<p><b>-sti1</b></p>
<p>Output reduced inverse suffix array (sti1tab) to file.</p>
<p><b>-bwt</b></p>
<p>Output Burrows-Wheeler Transformation (bwttab) to file.</p>
<p><b>-bck</b></p>
<p>Output bucket boundaries (bcktab) to file.</p>
<p><b>-skp</b></p>
<p>Output skip values (skptab) to file.</p>
<p><b>-lcp</b></p>
<p>Output longest common prefix lengths (lcptab) to file.</p>
<p><b>-allout</b></p>
<p>Output all index tables to files.</p>
<p><b>-maxdepth</b> &lt;len&gt;</p>
<p>Restrict the sorting to prefixes of the given length.</p>
<p><b>-v</b></p>
<p>Verbose mode</p>
<p><b>-version</b></p>
<p>Show the version of the Vmatch package.</p>
<p><b>-help</b></p>
<p>Show help.</p> <h2>RETURNS</h2>
<p>If an error occurs, the program exits with error code 1. Otherwise, the exit code is 0.</p> <h2>SEE ALSO</h2>
<p>mkdna6idx(1)</p>
