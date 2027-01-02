---
title: "dcm_add_fragments(1)"
name: "dcm_add_fragments"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm_add_fragments/"
description: "dcm_add_fragments – Dump element from DICOM file to another"
---

<p>dcm_add_fragments – Dump element from DICOM file to another 	</p> <h2>SYNOPSIS</h2>
<pre><code>dcm_add_fragments [-t] [-x xfer] filein fileout f1 [f2...]</code></pre><h2>DESCRIPTION</h2>
<p><i>dcm_add_fragments</i> adds elements from one DICOM file into another</p>
 <h2>OPTIONS</h2>
<p><i>dcm_add_fragments</i> accepts the following options:</p>
<dl> 
<dt><b>-t</b></dt> 
<dd>Read file assuming DICOM Part 10 format</dd> 
<dt><b>-x</b></dt> 
<dd>Specify transfer syntax for output</dd> 
<dt><b>filein</b></dt> 
<dd>Input file</dd> 
<dt><b>fileout</b></dt> 
<dd>Output file</dd> 
<dt><b>f1</b></dt> 
<dd>First fragment to add</dd> 
<dt><b>f2</b></dt> 
<dd>Zero or more fragments to add    </dd>
</dl>
