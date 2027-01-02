---
title: "nib-diff(1)"
name: "nib-diff"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nib-diff/"
description: "nib-diff – Python3 bindings to various neuroimaging data formats"
---

<p>nib-diff – Python3 bindings to various neuroimaging data formats</p> <h2>SYNOPSIS</h2>
<pre><code>nib-diff [OPTIONS] [FILE ...]</code></pre><h2>DESCRIPTION</h2>
<p>Quick summary of the differences among a set of neuroimaging files</p> <h3>Notes:</h3>
<dl> 
 
<dd>- difference in data types for header fields will be detected, but</dd> 
 
<dd>endianness difference will not be detected. It is done so to compare files with native endianness used in data files.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Make more noise. Could be specified multiple times</dd> 
<dt><b>-H</b> HEADER_FIELDS, <b>--header-fields</b>=<i>HEADER_FIELDS</i></dt> 
<dd>Header fields (comma separated) to be printed as well (if present)</dd> 
<dt><b>--ma</b>=<i>DATA_MAX_ABS_DIFF</i>, <b>--data-max-abs-diff</b>=<i>DATA_MAX_ABS_DIFF</i></dt> 
<dd>Maximal absolute difference in data between files to tolerate.</dd> 
<dt><b>--mr</b>=<i>DATA_MAX_REL_DIFF</i>, <b>--data-max-rel-diff</b>=<i>DATA_MAX_REL_DIFF</i></dt> 
<dd>Maximal relative difference in data between files to tolerate. If <b>--data-max-abs-diff</b> is also specified, only the data points with absolute difference greater than that value would be considered for relative difference check.</dd> 
<dt><b>--dt</b>=<i>DTYPE</i>, <b>--datatype</b>=<i>DTYPE</i></dt> 
<dd>Enter a numpy datatype such as 'float32'.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
