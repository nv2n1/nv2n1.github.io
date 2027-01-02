---
title: "tbl2asn(1)"
name: "tbl2asn"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tbl2asn/"
description: "tbl2asn – prepare a GenBank submission using an ASCII feature table"
---

<p>tbl2asn – prepare a GenBank submission using an ASCII feature table</p> <h2>SYNOPSIS</h2>
<pre><code>tbl2asn [-] [-A str] [-C str] [-D filename] [-E] [-F str] [-G str] [-H str] [-J] [-K] [-L] [-M str] [-N n] [-O] [-P] [-Q str] [-R] [-S] [-T] [-U] [-V str] [-W] [-X str] [-Y filename] [-Z filename] [-a str] [-b] [-c str] [-f filename] [-g] [-h] [-i filename] [-j str] [-k str] [-l str] [-m str] [-n str] [-o filename] [-p str] [-q] [-r str] [-s] [-t filename] [-u] [-v] [-w filename] [-x str] [-y str] [-z]</code></pre><h2>DESCRIPTION</h2>
<p><b>tbl2asn</b> reads a template along with sequence and table files, and outputs ASN.1 for submission to GenBank. Thus, the submitter does not need to read each set of table and sequence files into Sequin. Furthermore, the template file can contain the organism and submitter information common to all records, obviating the need to input these data for each sequence/table pair.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-a</b> <i>str</i></dt> 
<dd>Accession</dd> 
<dt><b>-C</b> <i>str</i></dt> 
<dd>Genome Center tag</dd> 
<dt><b>-D</b> <i>filename</i></dt> 
<dd>Descriptors file</dd> 
<dt><b>-E</b></dt> 
<dd>Recurse</dd> 
<dt><b>-F</b></dt> 
<dd>Feature ID links:</dd>
</dl> <dl> 
<dt>o</dt> 
<dd>By Overlap</dd> 
<dt>p</dt> 
<dd>By Product</dd> 
<dt>l</dt> 
<dd>By Label and Location</dd> 
<dt>s</dt> 
<dd>Suppress links forced by <b>-M</b></dd>
</dl> <dl> 
<dt><b>-G</b> <i>str</i></dt> 
<dd>Alignment Gap Flags (comma separated fields, e.g., <b>p,-,-,-,?,.</b> ) <b>n</b> Nucleotide or <b>p</b> Protein, Begin, Middle, End Gap Characters, Missing Characters, Match Characters Alignment middle Gap characters</dd> 
<dt><b>-H</b> <i>str</i></dt> 
<dd>Hold until publication:</dd>
</dl> <dl> 
<dt>y</dt> 
<dd>For one year</dd> 
<dt><i>mm/dd/yyyy</i></dt> 
<dd>Until the specified date</dd>
</dl> <dl> 
<dt><b>-J</b></dt> 
<dd>Delayed genomic product set</dd> 
<dt><b>-K</b></dt> 
<dd>Safe Bioseq-set</dd> 
<dt><b>-L</b></dt> 
<dd>Force Local protein_id/transcript_id</dd> 
<dt><b>-M</b> <i>str</i></dt> 
<dd>Master genome flags:</dd>
</dl> <dl> 
<dt>n</dt> 
<dd>Normal</dd> 
<dt>b</dt> 
<dd>Big sequence</dd> 
<dt>p</dt> 
<dd>Power option</dd> 
<dt>t</dt> 
<dd>TSA</dd>
</dl> <dl> 
<dt><b>-N</b> <i>n</i></dt> 
<dd>Project version number</dd> 
<dt><b>-O</b></dt> 
<dd>Allow run-on ORFs</dd> 
<dt><b>-P</b></dt> 
<dd>Remote publication lookup</dd> 
<dt><b>-Q</b></dt> 
<dd>mRNA title policy</dd>
</dl> <dl> 
<dt>s</dt> 
<dd>Special mRNA titles</dd> 
<dt>r</dt> 
<dd>RefSeq mRNA titles</dd>
</dl> <dl> 
<dt><b>-R</b></dt> 
<dd>Remote sequence record fetching from ID</dd> 
<dt><b>-S</b></dt> 
<dd>Smart feature annotation</dd> 
<dt><b>-T</b></dt> 
<dd>Remote Taxonomy lookup</dd> 
<dt><b>-U</b></dt> 
<dd>Remove Unnecessary gene xref</dd> 
<dt><b>-V</b> <i>str</i></dt> 
<dd>Verification (combine any of the following letters)</dd>
</dl> <dl> 
<dt>v</dt> 
<dd>Validate with Normal Stringency</dd> 
<dt>r</dt> 
<dd>Validate without Country Check</dd> 
<dt>c</dt> 
<dd>BarCode validation</dd> 
<dt>b</dt> 
<dd>Generate GenBank Flatfile</dd> 
<dt>g</dt> 
<dd>Generate Gene Report</dd> 
<dt>t</dt> 
<dd>Validate with TSA check</dd>
</dl> <dl> 
<dt><b>-W</b></dt> 
<dd>Log progress</dd> 
<dt><b>-X</b> <i>str</i></dt> 
<dd>Extra flags (combine any of the following letters)</dd>
</dl> <dl> 
<dt>A</dt> 
<dd>Automatic definition line generation</dd> 
<dt>C</dt> 
<dd>Apply Comments in <b>.cmt</b> files to all sequences</dd> 
<dt>E</dt> 
<dd>Treat like Eukarypota in the discrepancy report</dd>
</dl> <dl> 
<dt><b>-Y</b> <i>filename</i></dt> 
<dd>Read a comment string from <i>filename</i></dd> 
<dt><b>-Z</b> <i>filename</i></dt> 
<dd>Write a discrepancy report to <i>filename</i></dd> 
<dt><b>-a</b> <i>str</i></dt> 
<dd>File type:</dd>
</dl> <dl> 
<dt>a</dt> 
<dd>Any (default)</dd> 
<dt>r20u</dt> 
<dd>Runs of 20+ Ns are gaps, 100 Ns are unknown length</dd> 
<dt>r20k</dt> 
<dd>Runs of 20+ Ns are gaps, 100 Ns are known length</dd> 
<dt>r10u</dt> 
<dd>Runs of 10+ Ns are gaps, 100 Ns are unknown length</dd> 
<dt>r10k</dt> 
<dd>Runs of 10+ Ns are gaps, 100 Ns are known length</dd> 
<dt>s</dt> 
<dd>FASTA Set (<b>s</b> Batch, <b>s1</b> Pop, <b>s2</b> Phy, <b>s3</b> Mut, <b>s4</b> Eco, <b>s9</b> Small-genome)</dd> 
<dt>d</dt> 
<dd>FASTA Delta</dd> 
<dt>di</dt> 
<dd>FASTA Delta with Implicit Gaps</dd> 
<dt>l</dt> 
<dd>FASTA+Gap Alignment (<b>l</b> Batch, <b>l1</b> Pop, <b>l2</b> Phy, <b>l3</b> Mut, <b>l4</b> Eco, <b>l9</b> Small-genome)</dd> 
<dt>z</dt> 
<dd>FASTA with Gap Lines</dd> 
<dt>e</dt> 
<dd>PHRAP/ACE</dd> 
<dt>b</dt> 
<dd>ASN.1 (in conjunction with </dd>
</dl> <dl> 
<dt><b>-b</b></dt> 
<dd>Generate GenBank file (deprecated in favor of <b>-V b</b>)</dd> 
<dt><b>-c</b> <i>str</i></dt> 
<dd>Cleanup (combine any of the following letters)</dd>
</dl> <dl> 
<dt>d</dt> 
<dd>Correct Collection Dates (assume month first)</dd> 
<dt>D</dt> 
<dd>Correct Collection Dates (assume day first)</dd> 
<dt>b</dt> 
<dd>Append note to coding regions that overlap other coding regions with similar product names and do not contain 'ABC'</dd> 
<dt>x</dt> 
<dd>Extend partial ends of features by one or two nucleotides to abut gaps or sequence ends</dd> 
<dt>p</dt> 
<dd>Add exception to non-extendable partials</dd> 
<dt>s</dt> 
<dd>Add exception to short introns</dd> 
<dt>f</dt> 
<dd>Fix product names</dd>
</dl> <dl> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>Single table file</dd> 
<dt><b>-g</b></dt> 
<dd>Input is a genomic product set</dd> 
<dt><b>-h</b></dt> 
<dd>Convert general ID to note</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Single input file</dd> 
<dt><b>-j</b> <i>str</i></dt> 
<dd>Source qualifiers</dd> 
<dt><b>-k</b> <i>str</i></dt> 
<dd>CDS flags (combine any of the following letters)</dd>
</dl> <dl> 
<dt>c</dt> 
<dd>Annotate Longest ORF</dd> 
<dt>r</dt> 
<dd>Allow Runon ORFs</dd> 
<dt>m</dt> 
<dd>Allow Alternative Starts</dd> 
<dt>k</dt> 
<dd>Set Conflict on Mismatch</dd>
</dl> <dl> 
<dt><b>-l</b> <i>str</i></dt> 
<dd>Add type of evidence used to assert linkage across assembly gaps (only for TSA records). Must be one of the following:</dd>
</dl> <dl> 
<dt>paired-ends</dt> 
 
<dt>align-genus</dt> 
 
<dt>align-xgenus</dt> 
 
<dt>align-trnscpt</dt> 
 
<dt>within-clone</dt> 
 
<dt>clone-contig</dt> 
 
<dt>map</dt> 
 
<dt>strobe</dt> 

</dl> <dl> 
<dt><b>-m</b> <i>str</i></dt> 
<dd>Lineage to use for discrepancy report tests</dd> 
<dt><b>-n</b> <i>str</i></dt> 
<dd>Organism name</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Single output file</dd> 
<dt><b>-p</b> <i>str</i></dt> 
<dd>Path to files</dd> 
<dt><b>-q</b></dt> 
<dd>Set sequence ID from input file name</dd> 
<dt><b>-r</b> <i>str</i></dt> 
<dd>Path for results</dd> 
<dt><b>-s</b></dt> 
<dd>Read FASTAs as Set</dd> 
<dt><b>-t</b> <i>filename</i></dt> 
<dd>Read template from <i>filename</i></dd> 
<dt><b>-u</b></dt> 
<dd>Convert GenProdSet to NucProtSet</dd> 
<dt><b>-v</b></dt> 
<dd>Validate (deprecated in favor of <b>-V v</b>)</dd> 
<dt><b>-w</b> <i>filename</i></dt> 
<dd>Single structured comment file (overrides the use of <b>-X C</b>)</dd> 
<dt><b>-x</b> <i>str</i></dt> 
<dd>Suffix (default = <b>.fsa</b>)</dd> 
<dt><b>-y</b> <i>str</i></dt> 
 
<dt><b>-z</b></dt> 
<dd>Clean up log file Comment</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>Psequin</b>(1), <b>sbtedit</b>(1), /usr/share/doc/ncbi-tools-bin/tbl2asn.txt.gz, &lt;http://www.ncbi.nlm.nih.gov/Sequin/table.html&gt;.</p>
