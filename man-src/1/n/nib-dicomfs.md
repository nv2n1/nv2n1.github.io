---
title: "nib-dicomfs(1)"
name: "nib-dicomfs"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nib-dicomfs/"
description: "nib-dicomfs – FUSE filesystem on top of a directory with DICOMs"
---

<p>nib-dicomfs – FUSE filesystem on top of a directory with DICOMs</p> <h2>SYNOPSIS</h2>
<pre><code>nib-dicomfs [OPTIONS] &lt;DIRECTORY CONTAINING DICOMSs&gt; &lt;mount point&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>make noise. Could be specified multiple times</dd> 
<dt><b>-L</b>, <b>--follow-links</b></dt> 
<dd>Follow symbolic links in DICOM directory</dd>
</dl>
