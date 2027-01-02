---
title: "wham-build(1)"
name: "wham-build"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wham-build/"
description: "wham-build – Wisconsin's High-Throughput Alignment Method"
---

<p>wham-build – Wisconsin's High-Throughput Alignment Method</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>wham-build [options]* <b>-l</b> &lt;int&gt; &lt;ref_sequence&gt; &lt;basepath&gt; <b>-l</b> &lt;int&gt; specify the length of short reads &lt;ref_sequence&gt; comma-separated list of fiels with ref sequences &lt;basepath&gt; write wham data to files with this dir/basename</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> &lt;int&gt;</dt> 
<dd>report hits with &lt;=v errors (0-5), ignore qualities</dd> 
<dt><b>-p</b> &lt;int&gt;</dt> 
<dd>specify the number of fragments for alignments</dd> 
<dt><b>-m</b> &lt;int&gt;</dt> 
<dd>discard subsequences appearing more than &lt;int&gt; times (default: 100).</dd> 
<dt><b>-b</b> &lt;int&gt;</dt> 
<dd>specify the number of buckets</dd> 
<dt><b>-a</b></dt> 
<dd>find all valid matches (need much more memory)</dd> 
<dt><b>--mask</b></dt> 
<dd>keep masked characters in the sequences (default: on)</dd> 
<dt><b>--unmask</b></dt> 
<dd>discard masked characters in the sequences. Masks are treated as Ns</dd> 
<dt><b>--version</b></dt> 
<dd>print version information</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print this usage message</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
