---
title: "qcat(1)"
name: "qcat"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qcat/"
description: "qcat – demultiplexing Oxford Nanopore reads from FASTQ files"
---

<p>qcat – demultiplexing Oxford Nanopore reads from FASTQ files</p> <h2>DESCRIPTION</h2>
<p>usage: qcat [-h] [-V] [-l LOG] [--quiet] [-f FASTQ] [-b BARCODE_DIR]</p>
<dl> 
 
<dd>[-o OUTPUT] [--min-score MIN_QUAL] [--detect-middle] [-t THREADS] [--min-read-length MIN_LENGTH] [--tsv] [--trim] [-k {Auto,RAB204,RPB004/RLB001,NBD104/NBD114, <br/> RAB204/RAB214,VMK001,NBD103/NBD104,PBC001,PBK004/LWB001, <br/> RAB214,RBK004,PBC096,RBK001,NBD114,DUAL}] [--list-kits] [--guppy | <b>--epi2me</b> | <b>--dual</b> | <b>--simple]</b> [--no-batch] [--filter-barcodes] [--simple-barcodes SIMPLE_BARCODES]</dd>
</dl>
<p>Python command-line tool for demultiplexing Oxford Nanopore reads from FASTQ files</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-l</b> LOG, <b>--log</b> LOG</dt> 
<dd>Print debug information</dd> 
<dt><b>--quiet</b></dt> 
<dd>Don't print summary</dd>
</dl> <h3>General settings:</h3>
<dl> 
<dt><b>-f</b> FASTQ, <b>--fastq</b> FASTQ</dt> 
<dd>Barcoded read file</dd> 
<dt><b>-b</b> BARCODE_DIR, <b>--barcode_dir</b> BARCODE_DIR</dt> 
<dd>If specified, qcat will demultiplex reads to this folder</dd> 
<dt><b>-o</b> OUTPUT, <b>--output</b> OUTPUT</dt> 
<dd>Output file trimmed reads will be written to (default: stdout).</dd> 
<dt><b>--min-score</b> MIN_QUAL</dt> 
<dd>Minimum barcode score. Barcode calls with a lower score will be discarded. Must be between 0 and 100. (default: 60)</dd> 
<dt><b>--detect-middle</b></dt> 
<dd>Search for adapters in the whole read</dd> 
<dt><b>-t</b> THREADS, <b>--threads</b> THREADS</dt> 
<dd>Number of threads. Only works with in guppy mode</dd> 
<dt><b>--min-read-length</b> MIN_LENGTH</dt> 
<dd>Reads short than &lt;min-read-length&gt; after trimming will be discarded.</dd> 
<dt><b>--tsv</b></dt> 
<dd>Prints a tsv file containing barcode information each read to stdout.</dd> 
<dt><b>--trim</b></dt> 
<dd>Remove adapter and barcode sequences from reads.</dd> 
<dt><b>-k</b>, <b>--kit</b> {Auto,RAB204,RPB004/RLB001,NBD104/NBD114,RAB204/RAB214,</dt> 
<dd>VMK001,NBD103/NBD104,PBC001,PBK004/LWB001,RAB214,RBK004,PBC096, <br/> RBK001,NBD114,DUAL} Sequencing kit. Specifying the correct kit will improve sensitivity and specificity and runtime (default: auto)</dd> 
<dt><b>--list-kits</b></dt> 
<dd>List all supported kits</dd>
</dl> <h3>Demultiplexing modes:</h3>
<dl> 
<dt><b>--guppy</b></dt> 
<dd>Use Guppy's demultiplexing algorithm (default: false)</dd> 
<dt><b>--epi2me</b></dt> 
<dd>Use EPI2ME's demultiplexing algorithm (default: true)</dd> 
<dt><b>--dual</b></dt> 
<dd>Use dual barcoding algorithm</dd> 
<dt><b>--simple</b></dt> 
<dd>Use simple demultiplexing algorithm. Only looks for barcodes, not for adapter sequences. Use only for testing purposes!</dd>
</dl> <h3>EPI2ME options (only valid with --epi2me):</h3>
<dl> 
<dt><b>--no-batch</b></dt> 
<dd>Don't use information from multiple reads for kit detection (default: false)</dd> 
<dt><b>--filter-barcodes</b></dt> 
<dd>Filter rare barcode calls when run in batch mode</dd>
</dl> <h3>Simple options (only valid with --simple):</h3>
<dl> 
<dt><b>--simple-barcodes</b> SIMPLE_BARCODES</dt> 
<dd>Use 12 (standard) or 96 (extended) barcodes for demultiplexing  </dd>
</dl>
