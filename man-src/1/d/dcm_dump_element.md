---
title: "dcm_dump_element(1)"
name: "dcm_dump_element"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm_dump_element/"
description: "dcm_dump_element – Dump element from a DICOM file into to another"
---

<p>dcm_dump_element – Dump element from a DICOM file into to another </p> <h2>SYNOPSIS</h2>
<pre><code>dcm_dump_element [-b] [-t] [-v] group element filein fileout</code></pre><h2>DESCRIPTION</h2>
<p><i>dcm_dump_element</i> dumps element from DICOM file into another</p>
 <h2>OPTIONS</h2>
<p><i>dcm_dump_element</i> accepts the following options:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Input files are stored in big-endian byte order</dd> 
<dt><b>-t</b></dt> 
<dd>Read file assuming DICOM Part 10 format</dd> 
<dt><b>-v</b></dt> 
<dd>Place DCM facility in verbose mode</dd> 
<dt><b>group element</b></dt> 
<dd>The tag of the element to be dumped</dd> 
<dt><b>filein fileout</b></dt> 
<dd>Input and output files  </dd>
</dl> <h2>NOTES</h2>
<p>This is the method used to extract pixel data from images.</p>
