---
title: "hisat2-inspect(1)"
name: "hisat2-inspect"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hisat2-inspect/"
description: "hisat2-inspect – HISAT2 index inspector, wrapper script"
---

<p>hisat2-inspect – HISAT2 index inspector, wrapper script</p> <h2>SYNOPSIS</h2>
<pre><code>hisat2-inspect [options]* &lt;ht2_base&gt;</code></pre><h2>DESCRIPTION</h2>
<p>HISAT2 version 2.2.1 by Daehwan Kim (infphilo@gmail.com, http://www.ccb.jhu.edu/people/infphilo)</p>
<dl> 
<dt>&lt;ht2_base&gt;</dt> 
<dd>ht2 filename minus trailing .1.ht2/.2.ht2</dd>
<dd>By default, prints FASTA records of the indexed nucleotide sequences to standard out. With <b>-n</b>, just prints names. With <b>-s</b>, just prints a summary of the index parameters and sequences. With <b>-e</b>, preserves colors if applicable.</dd></dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--large-index</b></dt> 
<dd>force inspection of the 'large' index, even if a 'small' one is present.</dd> 
<dt><b>-a</b>/--across &lt;int&gt;</dt> 
<dd>Number of characters across in FASTA output (default: 60)</dd> 
<dt><b>-s</b>/--summary</dt> 
<dd>Print summary incl. ref names, lengths, index properties</dd> 
<dt><b>-n</b>/--names</dt> 
<dd>Print reference sequence names only</dd> 
<dt><b>--snp</b></dt> 
<dd>Print SNPs</dd> 
<dt><b>--ss</b></dt> 
<dd>Print splice sites</dd> 
<dt><b>--ss-all</b></dt> 
<dd>Print splice sites including those not in the global index</dd> 
<dt><b>--exon</b></dt> 
<dd>Print exons</dd> 
<dt><b>-e</b>/--ht2-ref</dt> 
<dd>Reconstruct reference from .ht2 (slow, preserves colors)</dd> 
<dt><b>-v</b>/--verbose</dt> 
<dd>Verbose output (for debugging)</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print detailed description of tool and its options</dd> 
<dt><b>--usage</b></dt> 
<dd>print this usage message</dd>
</dl>
<p>64-bit Built on Debian 21 January 2026 Compiler: gcc version 15.2.0 (Ubuntu 15.2.0-11ubuntu1) Options: <b>-O3</b> <b>-funroll-loops</b> <b>-g3</b> <b>-Wdate-time</b> <b>-D_FORTIFY_SOURCE</b>=<i>3</i> <b>-std</b>=<i>c</i>++11 Sizeof {int, long, long long, void*, size_t, off_t}: {4, 8, 8, 8, 8, 8}</p>
