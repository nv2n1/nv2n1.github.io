---
title: "xfmconcat(1)"
name: "xfmconcat"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfmconcat/"
description: "xfmconcat – concatenate MNI transform files"
---

<p>xfmconcat – concatenate MNI transform files</p>
 <h2>SYNOPSIS</h2>
<pre><code>xfmconcat input1.xfm [ input2.xfm... ] result.xfm</code></pre><h2>DESCRIPTION</h2>
<p><i>xfmconcat</i> concatenates a number of transforms together. The resulting transformation will have the effect of applying transformation <i>input1.xfm</i> then <i>input2.xfm</i>, etc., in that order.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite an existing file.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out progress information.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 1993 Peter Neelin</p>
