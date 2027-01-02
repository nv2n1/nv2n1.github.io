---
title: "asn2fsa(1)"
name: "asn2fsa"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asn2fsa/"
description: "asn2fsa – convert biological sequence data from ASN.1 to FASTA"
---

<p>asn2fsa – convert biological sequence data from ASN.1 to FASTA</p> <h2>SYNOPSIS</h2>
<pre><code>asn2fsa [-] [-A acc] [-D] [-E] [-H] [-L filename] [-T] [-a type] [-b] [-c] [-d path] [-e N] [-f path] [-g] [-h filename] [-i filename] [-k] [-l] [-m] [-o filename] [-p path] [-q filename] [-r] [-s] [-u] [-v filename] [-x str] [-y] [-z]</code></pre><h2>DESCRIPTION</h2>
<p><b>asn2fsa</b> converts biological sequence data from ASN.1 to FASTA.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-A</b> <i>acc</i></dt> 
<dd>Accession to fetch</dd> 
<dt><b>-D</b></dt> 
<dd>Use Dash for Gap</dd> 
<dt><b>-E</b></dt> 
<dd>Extended Seq-ids</dd> 
<dt><b>-H</b></dt> 
<dd>HTML spans</dd> 
<dt><b>-L</b> <i>filename</i></dt> 
<dd>Log file</dd> 
<dt><b>-T</b></dt> 
<dd>Use Threads</dd> 
<dt><b>-a</b> <i>type</i></dt> 
<dd>Input ASN.1 type:</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>Automatic (default)</dd> 
<dt>z</dt> 
<dd>Any</dd> 
<dt>e</dt> 
<dd>Seq-entry</dd> 
<dt>b</dt> 
<dd>Bioseq</dd> 
<dt>s</dt> 
<dd>Bioseq-set</dd> 
<dt>m</dt> 
<dd>Seq-submit</dd> 
<dt>t</dt> 
<dd>batch processing (suitable for official releases; autodetects specific type)</dd>
</dl> <dl> 
<dt><b>-b</b></dt> 
<dd>Bioseq-set is Binary</dd> 
<dt><b>-c</b></dt> 
<dd>Bioseq-set is Compressed</dd> 
<dt><b>-d</b> <i>path</i></dt> 
<dd>Path to ReadDB Database</dd> 
<dt><b>-e</b> <i>N</i></dt> 
<dd>Line length (70 by default; may range from 10 to 120)</dd> 
<dt><b>-f</b> <i>path</i></dt> 
<dd>Path to indexed FASTA data</dd> 
<dt><b>-g</b></dt> 
<dd>Expand delta gaps into <b>N</b>s</dd> 
<dt><b>-h</b> <i>filename</i></dt> 
<dd>Far component cache output file name</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Single input file (standard input by default)</dd> 
<dt><b>-k</b></dt> 
<dd>Local fetching</dd> 
<dt><b>-l</b></dt> 
<dd>Lock components in advance</dd> 
<dt><b>-m</b></dt> 
<dd>Master style for near segmented sequences</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Nucleotide Output file name</dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Path to ASN.1 Files</dd> 
<dt><b>-q</b> <i>filename</i></dt> 
<dd>Quality score output file name</dd> 
<dt><b>-r</b></dt> 
<dd>Remote fetching from NCBI</dd> 
<dt><b>-s</b></dt> 
<dd>Far genomic contig for quality scores</dd> 
<dt><b>-u</b></dt> 
<dd>Recurse</dd> 
<dt><b>-v</b> <i>filename</i></dt> 
<dd>Protein output file name</dd> 
<dt><b>-x</b> <i>str</i></dt> 
<dd>File selection substring (<b>.ent</b> by default) [String]</dd> 
<dt><b>-y</b></dt> 
<dd>Debugging</dd> 
<dt><b>-z</b></dt> 
<dd>Print quality score gap as -1</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asn2all</b>(1), <b>asn2asn</b>(1), <b>asn2ff</b>(1), <b>asn2gb</b>(1), <b>asn2xml</b>(1), <b>asndhuff</b>(1).</p>
