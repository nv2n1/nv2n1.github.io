---
title: "dcm_make_object(1)"
name: "dcm_make_object"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm_make_object/"
description: "dcm_make_object – Make a DICOM information object from an ASCII description."
---

<p>dcm_make_object – Make a DICOM information object from an ASCII description. 	</p> <h2>SYNOPSIS</h2>
<pre><code>dcm_make_object [-p pixels] [-v] fileout</code></pre><h2>DESCRIPTION</h2>
<p><i>dcm_make_object</i> creates a DICOM information object and stores it in a file. It reads a description of the data elements int the object from stdin and adds them to the information object.</p>
 <h2>OPTIONS</h2>
<p><i>dcm_make_object</i> accepts the following options:</p>
<dl> 
<dt><b>-p pixels</b></dt> 
<dd>Read raw pixel data from this file and add as 7FE0 0010</dd> 
<dt><b>-v</b></dt> 
<dd>Place DCM facility in verbose mode <b>fileout</b> Stores the DICOM object   </dd>
</dl>
