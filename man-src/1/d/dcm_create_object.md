---
title: "dcm_create_object(1)"
name: "dcm_create_object"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dcm_create_object/"
description: "dcm_create_object – Create a object in a DICOM File"
---

<p>dcm_create_object – Create a object in a DICOM File 	</p> <h2>SYNOPSIS</h2>
<pre><code>dcm_create_object [-i inputfile] [-p pixels] [-v] fileout</code></pre><h2>DESCRIPTION</h2>
<p><i>dcm_create_object</i> makes creates DICOM file from raw pixel data and an input source.</p>
 <h2>OPTIONS</h2>
<p><i>dcm_create_object</i> accepts the following options:</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Take input from this file rather than stdin</dd> 
<dt><b>-p pixels</b></dt> 
<dd>Read raw pixel data from this file and add as 7FE0 0010</dd> 
<dt><b>-v</b></dt> 
<dd>Place DCM facility in verbose mode</dd> 
<dt><b>fileout</b></dt> 
<dd>Name of the output file   </dd>
</dl>
