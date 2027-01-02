---
title: "elastichosts-upload(1)"
name: "elastichosts-upload"
section: "1"
letter: "e"
url: "/docs/linux/man/1-elastichosts-upload/"
description: "elastichosts-upload – upload disk images to ElasticHosts"
---

<p>elastichosts-upload – upload disk images to ElasticHosts</p> <h2>SYNOPSIS</h2>
<pre><code>elastichosts-upload [ OPTIONS ] FILENAME | BLOCK-DEVICE</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> CHUNK</dt> 
<dd>size of chunks (default: 5242880)</dd> 
<dt><b>-d</b> DRIVE-UUID</dt> 
<dd>UUID of existing drive to image (default: creates new drive)</dd> 
<dt><b>-n</b> NAME</dt> 
<dd>name for newly created drive (default: basename of FILENAME)</dd> 
<dt><b>-o</b> OFFSET</dt> 
<dd>byte offset from which to resume upload (default: 0)</dd> 
<dt><b>-z</b></dt> 
<dd>input image is gzipped</dd>
</dl>
