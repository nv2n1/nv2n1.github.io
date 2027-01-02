---
title: "dcm_dump_file(1)"
name: "dcm_dump_file"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm_dump_file/"
description: "dcm_dump_file – Dump the contents of a DICOM File"
---

<p>dcm_dump_file – Dump the contents of a DICOM File 	</p> <h2>SYNOPSIS</h2>
<pre><code>dcm_dump_file [-b] [-g] [-l] [-m mult] [-t] [-v] [-w flag] [-z] file [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>dcm_dump_file</i> dumps the contents of a DICOM V3 file to standard output in human readable form.</p>
 <h2>OPTIONS</h2>
<p><i>dcm_dump_file</i> accepts the following options:</p>
<dl> 
<dt><b>-b</b></dt> 
<dd>Input files are stored in big-endian byte order</dd> 
<dt><b>-e</b></dt> 
<dd>Exit on file open error. Do not process other files</dd> 
<dt><b>-g</b></dt> 
<dd>Remove group length elements</dd> 
<dt><b>-m mult</b></dt> 
<dd>Change VM limit from 0 to mult</dd> 
<dt><b>-v</b></dt> 
<dd>Place DCM facility in verbose mode</dd> 
<dt><b>-t</b></dt> 
<dd>Part 10 file</dd> 
<dt><b>-w</b></dt> 
<dd>Set open options; flag can be REPEAT</dd> 
<dt><b>-z</b></dt> 
<dd>Perform format conversion (verification) on data in files</dd> 
<dt><b>file</b></dt> 
<dd>One or more information objects to be dumped   </dd>
</dl>
