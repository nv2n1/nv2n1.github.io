---
title: "asn2all(1)"
name: "asn2all"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asn2all/"
description: "asn2all – generate reports from ASN.1 biological data"
---

<p>asn2all – generate reports from ASN.1 biological data</p> <h2>SYNOPSIS</h2>
<pre><code>asn2all [-] [-A acc] [-F filename] [-G] [-J n] [-K n] [-M] [-T] [-X] [-a type] [-b] [-c] [-d path] [-f format] [-h] [-i filename] [-k] [-l] [-n policy] [-o filename] [-p path] [-r] [-s db] [-v filename] [-x ext]</code></pre><h2>DESCRIPTION</h2>
<p><b>asn2all</b> is primarily intended for generating reports from the binary ASN.1 Bioseq-set release files downloaded from the NCBI ftp site (ncbi-asn1 directory). It can produce GenBank and GenPept flatfiles, FASTA sequence files, INSDSet structured XML, TinySeq XML, and Sequin-style 5-column feature tables.</p>
<p>The release files (which have the extension <b>.aso.gz</b>) should be uncompressed with <b><a href="/docs/linux/man/1-gunzip/">gunzip</a></b>(1), resulting in files with the extension <b>.aso</b>. For example, <b>gbpri1.aso</b> is the first file in the primate division, and the command</p> <p>gunzip gbpri1.aso.gz</p>
<p>will result in <b>gbpri1.aso</b> being created. The original <b>gbpri1.aso.gz</b> file is removed after successful decompression.</p><p>In <b>asn2all</b>, the name of the file to be processed is specified by the <b>-i</b> command line argument. Use <b>-a t</b> to indicate that it is a release file and <b>-b</b> to indicate that it is binary ASN.1. A text ASN.1 file obtained from Entrez can be processed by using <b>-a a</b> instead of <b>-a t -b</b>.</p>
<p>Nucleotide and protein records can be processed simultaneously. Use the <b>-o</b> argument to indicate the nucleotide output file, and the <b>-v</b> argument for the protein output file.</p>
<p>The <b>-f</b> argument determines the format to be generated, and is documented in more detail (along with other options) in the following section.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-A</b> <i>accession</i></dt> 
<dd>Accession to fetch; may take the form <i>accession</i><b>,</b><i>complexity</i><b>,</b><i>flags</i> where <i>complexity</i> should normally be <b>0</b> and a <i>flags</i> value of <b>-1</b> enables fetching of external features</dd> 
<dt><b>-F</b> <i>filename</i></dt> 
<dd>Accession Filter file</dd> 
<dt><b>-G</b></dt> 
<dd>Relaxed Genome Mapping</dd> 
<dt><b>-J</b> <i>n</i></dt> 
<dd>Seq-loc from</dd> 
<dt><b>-K</b> <i>n</i></dt> 
<dd>Seq-loc to</dd> 
<dt><b>-M</b></dt> 
<dd>Seq-loc Minus strand</dd> 
<dt><b>-T</b></dt> 
<dd>Use Threads</dd> 
<dt><b>-X</b></dt> 
<dd>EXtended qualifier output</dd> 
<dt><b>-a</b> <i>type</i></dt> 
<dd>Input ASN.1 type:</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>Automatic (default)</dd> 
<dt>c</dt> 
<dd>Catenated</dd> 
<dt>p</dt> 
<dd>Piped</dd> 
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
<dd>Batch Bioseq-set</dd> 
<dt>u</dt> 
<dd>Batch Seq-submit</dd>
</dl> <dl> 
<dt><b>-b</b></dt> 
<dd>Bioseq-set is Binary</dd> 
<dt><b>-c</b></dt> 
<dd>Bioseq-set is Compressed</dd> 
<dt><b>-d</b> <i>path</i></dt> 
<dd>Path to indexed binary ASN.1 Data</dd> 
<dt><b>-f</b> <i>format</i></dt> 
<dd>Output Format:</dd>
</dl> <dl> 
<dt>g</dt> 
<dd>GenBank/GenPept (default)</dd> 
<dt>m</dt> 
<dd>GenBank Master Style</dd> 
<dt>f</dt> 
<dd>FASTA</dd> 
<dt>d</dt> 
<dd>CDS FASTA</dd> 
<dt>e</dt> 
<dd>Gene FASTA</dd> 
<dt>r</dt> 
<dd>Regenerated Defline</dd> 
<dt>t</dt> 
<dd>Sequin-style 5-column feature table</dd> 
<dt>y</dt> 
<dd>TinySet XML (akin to FASTA)</dd> 
<dt>s</dt> 
<dd>INSDSet XML (akin to GenBank/GenPept)</dd> 
<dt>a</dt> 
<dd>structurally equivalent text ASN.1</dd> 
<dt>x</dt> 
<dd>structurally equivalent XML</dd> 
<dt>c</dt> 
<dd>cache components</dd>
</dl> <dl> 
<dt><b>-h</b></dt> 
<dd>Display extra Help message</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Input file name (standard input by default)</dd> 
<dt><b>-k</b></dt> 
<dd>Enable local fetching</dd> 
<dt><b>-l</b></dt> 
<dd>Lock components in advance</dd> 
<dt><b>-n</b> <i>policy</i></dt> 
<dd>Near FASTA policy:</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>All</dd> 
<dt>n</dt> 
<dd>Near only (default)</dd> 
<dt>f</dt> 
<dd>Far only</dd>
</dl> <dl> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Nucleotide Output file name</dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Path to files</dd> 
<dt><b>-r</b></dt> 
<dd>Enable Remote fetching</dd> 
<dt><b>-s</b> <i>db</i></dt> 
<dd>Source database:</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>Any (default)</dd> 
<dt>w</dt> 
<dd>Exclude segmented sequences</dd>
</dl> <dl> 
<dt><b>-v</b> <i>filename</i></dt> 
<dd>Protein output file name</dd> 
<dt><b>-x</b> <i>ext</i></dt> 
<dd>File selection suffix when working with entire directories. (default is <b>.aso</b>)</dd>
</dl> <h2>EXAMPLES</h2>
<p>The command</p> <p> <br/> asn2all -i gbpri1.aso -a t -b -f g -o gbpri1.nuc -v gbpri1.prt</p>
<p>will generate GenBank and GenPept reports from <b>gbpri1.aso</b>.</p><h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asn2asn</b>(1), <b>asn2ff</b>(1), <b>asn2fsa</b>(1), <b>asn2gb</b>(1), <b>asn2idx</b>(1), <b>asn2xml</b>(1), <b>asndhuff</b>(1), <b>gene2xml</b>(1), <b><a href="/docs/linux/man/1-gunzip/">gunzip</a></b>(1).</p>
