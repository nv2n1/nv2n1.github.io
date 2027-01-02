---
title: "nib-ls(1)"
name: "nib-ls"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nib-ls/"
description: "nib-ls – 'ls' for neuroimaging files"
---

<p>nib-ls – 'ls' for neuroimaging files</p> <h2>SYNOPSIS</h2>
<pre><code>nib-ls [OPTIONS] [FILE ...]</code></pre><h2>DESCRIPTION</h2>
<p>Output a summary table for neuroimaging files (resolution, dimensionality, etc.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Make more noise. Could be specified multiple times</dd> 
<dt><b>-H</b> HEADER_FIELDS, <b>--header-fields</b>=<i>HEADER_FIELDS</i></dt> 
<dd>Header fields (comma separated) to be printed as well (if present)</dd> 
<dt><b>-s</b>, <b>--stats</b></dt> 
<dd>Output basic data statistics</dd> 
<dt><b>-c</b>, <b>--counts</b></dt> 
<dd>Output counts - number of entries for each numeric value (useful for int ROI maps)</dd> 
<dt><b>--all-counts</b></dt> 
<dd>Output all counts, even if number of unique values &gt; 1000</dd> 
<dt><b>-z</b>, <b>--zeros</b></dt> 
<dd>Include zeros into output basic data statistics (<b>--stats</b>, <b>--counts</b>)</dd>
</dl>
