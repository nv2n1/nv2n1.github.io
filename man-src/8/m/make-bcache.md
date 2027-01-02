---
title: "make-bcache(8)"
name: "make-bcache"
section: "8"
letter: "m"
url: "/docs/linux/man/8-make-bcache/"
description: "make-bcache – create a cache device"
---

<p>make-bcache – create a cache device</p> <h2>SYNOPSIS</h2>
<pre><code>make-bcache [ -U UUID ] [ -b bucket-size ] device</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>Create a cache</dd> 
<dt><b>-B</b></dt> 
<dd>Create a backing device (kernel functionality not yet implemented)</dd> 
<dt><b>-U <i>UUID</i></b></dt> 
<dd>Create a cache device with the specified UUID</dd> 
<dt><b>-b <i>bucket-size</i></b></dt> 
<dd>Specifies the bucket size. Allocation is done in terms of buckets, and cache hits are counted per bucket; thus a smaller bucket size will give better cache utilization, but poorer write performance. The bucket size is intended to be equal to the size of your SSD's erase blocks, which seems to be 128k-512k for most SSDs. Must be a power of two; accepts human readable units. Defaults to 128k.</dd>
</dl>
