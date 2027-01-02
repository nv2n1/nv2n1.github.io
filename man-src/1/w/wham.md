---
title: "wham(1)"
name: "wham"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wham/"
description: "wham – Wisconsin's High-Throughput Alignment Method"
---

<p>wham – Wisconsin's High-Throughput Alignment Method</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>wham [options]* {&lt;readfile&gt; | <b>-1</b> &lt;m1file&gt; <b>-2</b> &lt;m2file&gt;} &lt;basepath&gt; &lt;output&gt; &lt;readfile&gt; comma-separated list of files containing unpaired reads &lt;m1file&gt; comma-separated list of files containing upstream mates &lt;m2file&gt; comma-separated list of files containing downstream mates &lt;basepath&gt; write wham data to files with this dir/basename &lt;output&gt; file to write alignments to</dd>
</dl> <h3>Input options:</h3>
<dl> 
<dt><b>-l</b> &lt;int&gt;</dt> 
<dd>use first &lt;int&gt; bases in each read</dd>
</dl> <h3>Alignment options:</h3>
<dl> 
<dt><b>-v</b> &lt;int&gt;</dt> 
<dd>specify the max number of errors in a reported alignment.</dd> 
<dt><b>-g</b>/--gap &lt;int&gt;</dt> 
<dd>specify the max number of gaps in a reported alignment.</dd> 
<dt><b>-e</b>/--maqerr &lt;int&gt;</dt> 
<dd>max sum of mismatch quals across alignment</dd> 
<dt><b>--nofw</b>/--norc</dt> 
<dd>do not align to forward/reverse-complement ref strand</dd> 
<dt><b>--nofr</b>/--norf</dt> 
<dd>do not align to mate1/mate2 strand: fw/rev, rev/fw.</dd> 
<dt><b>-I</b>/--minins &lt;int&gt;</dt> 
<dd>minimum insert size for paired-end alignment (default: 0).</dd> 
<dt><b>-X</b>/--maxins &lt;int&gt;</dt> 
<dd>maximum insert size for paired-end alignment (default: 250).</dd>
</dl> <h3>Reporting options:</h3>
<dl> 
<dt><b>-k</b> &lt;int&gt;</dt> 
<dd>report up to &lt;int&gt; valid alignemtns per read (default: 1).</dd> 
<dt><b>-a</b>/--all</dt> 
<dd>report all valid alignments per read.</dd> 
<dt><b>--best</b></dt> 
<dd>reprot valid alignments in a sorted order of quality.</dd> 
<dt><b>-m</b> &lt;int&gt;</dt> 
<dd>discard reads with more than &lt;int&gt; valid alignmetns.</dd>
</dl> <h3>Output options:</h3>
<dl> 
<dt><b>-S</b>/--sam</dt> 
<dd>write alignment in SAM format</dd> 
<dt><b>--al</b> &lt;fname&gt;</dt> 
<dd>write aligned reads/pairs to file(s) &lt;fname&gt;</dd> 
<dt><b>--un</b> &lt;fname&gt;</dt> 
<dd>write unaligned reads/pairs to file(s) &lt;fname&gt;</dd>
</dl> <h3>Performance options:</h3>
<dl> 
<dt><b>-t</b> &lt;int&gt;</dt> 
<dd>specify the number of threads</dd> 
<dt><b>--nocat</b></dt> 
<dd>do not concatenate results from various threads</dd> 
<dt><b>--step</b> &lt;int&gt;</dt> 
<dd>specify the number of indexes that fit into memory.</dd>
</dl> <h3>Other options:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>print version information</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print this usage message</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
