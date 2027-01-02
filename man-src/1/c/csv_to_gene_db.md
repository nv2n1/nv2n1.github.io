---
title: "csv_to_gene_db(1)"
name: "csv_to_gene_db"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csv_to_gene_db/"
description: "csv_to_gene_db – generate the appropriate headers for srst2"
---

<p>csv_to_gene_db – generate the appropriate headers for srst2</p> <h2>SYNOPSIS</h2>
<pre><code>csv_to_gene_db [options]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the SRST2 suite.</p>
<p>take csv table detailing clustering etc and sequences for gene DB, write as fasta expected csv file format:</p>
<dl> 
 
<dd>seqID,clusterid,gene,allele,(DNAseq),other....</dd>
</dl>
<p>headers in output will be srst2 compatible, ie [clusterID]__[gene]__[allele]__[seqID] [other stuff] sequence can be read from a specified column or from a fasta file (specify which column contains fasta header to match in seqs file)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-t</b> TABLE_FILE, <b>--table</b>=<i>TABLE_FILE</i></dt> 
<dd>table to read (csv)</dd> 
<dt><b>-o</b> OUTPUT_FILE, <b>--out</b>=<i>OUTPUT_FILE</i></dt> 
<dd>output file (fasta)</dd> 
<dt><b>-s</b> SEQ_COL, <b>--seq_col</b>=<i>SEQ_COL</i></dt> 
<dd>column number containing sequences</dd> 
<dt><b>-f</b> FASTA_FILE, <b>--fasta</b>=<i>FASTA_FILE</i></dt> 
<dd>fasta file to read sequences from (must specify which column in the table contains the sequence names that match the fasta file headers)</dd> 
<dt><b>-c</b> HEADERS_COL, <b>--headers_col</b>=<i>HEADERS_COL</i></dt> 
<dd>column number that contains the sequence names that match the fasta file headers</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
