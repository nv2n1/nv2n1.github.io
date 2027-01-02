---
title: "hisat2-build(1)"
name: "hisat2-build"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hisat2-build/"
description: "hisat2-build – HISAT2 indexer, wrapper script"
---

<p>hisat2-build – HISAT2 indexer, wrapper script</p> <h2>SYNOPSIS</h2>
<pre><code>hisat2-build [options]* &lt;reference_in&gt; &lt;ht2_index_base&gt;</code></pre><h2>DESCRIPTION</h2>
<p>HISAT2 version 2.2.1 by Daehwan Kim (infphilo@gmail.com, http://www.ccb.jhu.edu/people/infphilo)</p>
<dl> 
<dt>reference_in</dt> 
<dd>comma-separated list of files with ref sequences</dd> 
<dt>hisat2_index_base</dt> 
<dd>write ht2 data to files with this dir/basename</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>reference sequences given on cmd line (as &lt;reference_in&gt;)</dd> 
<dt><b>--large-index</b></dt> 
<dd>force generated index to be 'large', even if ref has fewer than 4 billion nucleotides</dd> 
<dt><b>-a</b>/--noauto</dt> 
<dd>disable automatic <b>-p</b>/--bmax/--dcv memory-fitting</dd> 
<dt><b>-p</b> &lt;int&gt;</dt> 
<dd>number of threads</dd> 
<dt><b>--bmax</b> &lt;int&gt;</dt> 
<dd>max bucket sz for blockwise suffix-array builder</dd> 
<dt><b>--bmaxdivn</b> &lt;int&gt;</dt> 
<dd>max bucket sz as divisor of ref len (default: 4)</dd> 
<dt><b>--dcv</b> &lt;int&gt;</dt> 
<dd>diff-cover period for blockwise (default: 1024)</dd> 
<dt><b>--nodc</b></dt> 
<dd>disable diff-cover (algorithm becomes quadratic)</dd> 
<dt><b>-r</b>/--noref</dt> 
<dd>don't build .3/.4.ht2 (packed reference) portion</dd> 
<dt><b>-3</b>/--justref</dt> 
<dd>just build .3/.4.ht2 (packed reference) portion</dd> 
<dt><b>-o</b>/--offrate &lt;int&gt;</dt> 
<dd>SA is sampled every 2^offRate BWT chars (default: 5)</dd> 
<dt><b>-t</b>/--ftabchars &lt;int&gt;</dt> 
<dd># of chars consumed in initial lookup (default: 10)</dd> 
<dt><b>--localoffrate</b> &lt;int&gt;</dt> 
<dd>SA (local) is sampled every 2^offRate BWT chars (default: 3)</dd> 
<dt><b>--localftabchars</b> &lt;int&gt;</dt> 
<dd># of chars consumed in initial lookup in a local index (default: 6)</dd> 
<dt><b>--snp</b> &lt;path&gt;</dt> 
<dd>SNP file name</dd> 
<dt><b>--haplotype</b> &lt;path&gt;</dt> 
<dd>haplotype file name</dd> 
<dt><b>--ss</b> &lt;path&gt;</dt> 
<dd>Splice site file name</dd> 
<dt><b>--exon</b> &lt;path&gt;</dt> 
<dd>Exon file name</dd> 
<dt><b>--repeat-ref</b> &lt;path&gt;</dt> 
<dd>Repeat reference file name</dd> 
<dt><b>--repeat-info</b> &lt;path&gt;</dt> 
<dd>Repeat information file name</dd> 
<dt><b>--repeat-snp</b> &lt;path&gt;</dt> 
<dd>Repeat snp file name</dd> 
<dt><b>--repeat-haplotype</b> &lt;path&gt;</dt> 
<dd>Repeat haplotype file name</dd> 
<dt><b>--seed</b> &lt;int&gt;</dt> 
<dd>seed for random number generator</dd> 
<dt><b>-q</b>/--quiet</dt> 
<dd>disable verbose output (for debugging)</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print detailed description of tool and its options</dd> 
<dt><b>--usage</b></dt> 
<dd>print this usage message</dd> 
<dt><b>--version</b></dt> 
<dd>print version information and quit</dd>
</dl>
<p>64-bit Built on Debian 21 January 2026 Compiler: gcc version 15.2.0 (Ubuntu 15.2.0-11ubuntu1) Options: <b>-O3</b> <b>-funroll-loops</b> <b>-g3</b> <b>-Wdate-time</b> <b>-D_FORTIFY_SOURCE</b>=<i>3</i> <b>-std</b>=<i>c</i>++11 Sizeof {int, long, long long, void*, size_t, off_t}: {4, 8, 8, 8, 8, 8}</p>
