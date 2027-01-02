---
title: "dcm-getframe(1)"
name: "dcm-getframe"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm-getframe/"
description: "dcm-getframe – print a frame from a DICOM PS3.10 file to standard output"
---

<p>dcm-getframe – print a frame from a DICOM PS3.10 file to standard output</p>
 <h2>SYNOPSIS</h2>
<pre><code>dcm-getframe [-hViw] file frame-number</code></pre><h2>DESCRIPTION</h2>
<p>Print a frame from a DICOM PS3.10 file to standard output.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help message (usage summary) and exit.  </dd> 
<dt><b>-V</b></dt> 
<dd>Display version and exit.  </dd> 
<dt><b>-o OUTPUT-FILENAME</b></dt> 
<dd>Write frame to OUTPUT-FILENAME. By default, the frame will be written to stdout.  </dd> 
<dt><b>-i</b></dt> 
<dd>Show info messages.  </dd> 
<dt><b>-w</b></dt> 
<dd>Show warning messages.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>dcm-getframe</b> returns 0 on success, 1 if a file could not be read or 2 if the arguments are invalid.</p>
