---
title: "dcm_diff(1)"
name: "dcm_diff"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm_diff/"
description: "dcm_diff – Compare the attributes in two DICOM files."
---

<p>dcm_diff – Compare the attributes in two DICOM files. 	</p> <h2>SYNOPSIS</h2>
<pre><code>dcm_diff [-b] [-t] [-v] [-g] [-o] [-z] file1 file2</code></pre><h2>DESCRIPTION</h2>
<p><i>dcm_diff</i> reads the user designated files and compares attribute values. Differencs are printed to the standard output.</p>
 <h2>OPTIONS</h2>
<p><i>dcm_diff</i> accepts the following options:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Input files are stored in big-endian byte order</dd> 
<dt><b>-g</b></dt> 
<dd>Remove group length elements</dd> 
<dt><b>-l</b></dt> 
<dd>Use (retired) length-to-end attribute for object length</dd> 
<dt><b>-o</b></dt> 
<dd>Place output in verbose mode</dd> 
<dt><b>-t</b></dt> 
<dd>Read file assuming DICOM Part 10 format</dd> 
<dt><b>-v</b></dt> 
<dd>Place DCM facility in verbose mode</dd> 
<dt><b>-z</b></dt> 
<dd>Perform format conversion (verificatioon) on data in files</dd> 
<dt><b>file1 file2</b></dt> 
<dd>Comparison files    </dd>
</dl>
