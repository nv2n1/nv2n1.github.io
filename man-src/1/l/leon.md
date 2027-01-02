---
title: "leon(1)"
name: "leon"
section: "1"
letter: "l"
url: "/docs/linux/man/1-leon/"
description: "leon – reference free compression for NGS reads"
---

<p>leon – reference free compression for NGS reads</p> <h2>OPTIONS</h2> <h3>leon options</h3>
<dl> 
<dt><b>-file</b></dt> 
<dd>(1 arg) : input file (e.g. FASTA/FASTQ for compress or .leon file for decompress)</dd> 
<dt><b>-c</b></dt> 
<dd>(0 arg) : compression</dd> 
<dt><b>-d</b></dt> 
<dd>(0 arg) : decompression</dd> 
<dt><b>-nb-cores</b></dt> 
<dd>(1 arg) : number of cores (default is the available number of cores) [default '0']</dd> 
<dt><b>-lossless</b></dt> 
<dd>(0 arg) : switch to lossless compression for qualities (default is lossy. lossy has much higher compression rate, and the loss is in fact a gain. lossy is better!)</dd>
</dl> <h3>compression options</h3>
<dl> 
<dt><b>-kmer-size</b></dt> 
<dd>(1 arg) : size of a kmer [default '31']</dd> 
<dt><b>-abundance</b></dt> 
<dd>(1 arg) : abundance threshold for solid kmers (default inferred) [default '']</dd> 
<dt><b>-init-iterator</b></dt> 
<dd>(0 arg) : init iterator for ibank mode</dd> 
<dt><b>-seq-only</b></dt> 
<dd>(0 arg) : store dna seq only, header and quals are discarded, will decompress to fasta (same as <b>-noheader</b> <b>-noqual</b>)</dd> 
<dt><b>-noheader</b></dt> 
<dd>(0 arg) : discard header</dd> 
<dt><b>-noqual</b></dt> 
<dd>(0 arg) : discard quality scores</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
