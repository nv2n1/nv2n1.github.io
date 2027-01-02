---
title: "dcm_rm_element(1)"
name: "dcm_rm_element"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm_rm_element/"
description: "dcm_rm_element – Remove an element from a DICOM file"
---

<p>dcm_rm_element – Remove an element from a DICOM file 	</p> <h2>SYNOPSIS</h2>
<pre><code>dcm_rm_element [-b] [-t] [-v] group element filein fileout</code></pre><h2>DESCRIPTION</h2>
<p><i>dcm_rm_element</i> removes and element from DICOM file while writing into an output file.</p>
 <h2>OPTIONS</h2>
<p><i>dcm_rm_element</i> accepts the following options:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Input files are stored in big-endian byte order</dd> 
<dt><b>-t</b></dt> 
<dd>Read file assuming DICOM Part 10 format</dd> 
<dt><b>-v</b></dt> 
<dd>Place DCM facility in verbose mode</dd> 
<dt><b>group element</b></dt> 
<dd>The tag of the element to be removed</dd> 
<dt><b>filein fileout</b></dt> 
<dd>Input and output files    </dd>
</dl>
