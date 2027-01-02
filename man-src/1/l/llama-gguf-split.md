---
title: "llama-gguf-split(1)"
name: "llama-gguf-split"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llama-gguf-split/"
description: "llama-gguf-split – llama-gguf-split"
---

<p>llama-gguf-split – llama-gguf-split</p> <h2>DESCRIPTION</h2>
<p>usage: llama-gguf-split [options] GGUF_IN GGUF_OUT</p>
<p>Apply a GGUF operation on IN to OUT. options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show version and build info</dd> 
<dt><b>--split</b></dt> 
<dd>split GGUF to multiple GGUF (enabled by default)</dd> 
<dt><b>--merge</b></dt> 
<dd>merge multiple GGUF to a single GGUF</dd> 
<dt><b>--split-max-tensors</b></dt> 
<dd>max tensors in each split (default: 128)</dd>
</dl>
<p><b>--split-max-size</b> N(M|G) max size per split</p>
<p><b>--no-tensor-first-split</b> do not add tensors to the first split (disabled by default)</p>
<dl> 
<dt><b>--dry-run</b></dt> 
<dd>only print out a split plan and exit, without writing any new files</dd> 
<dt><b>--delete-splits</b></dt> 
<dd>delete the split files during merge to free up disk space WARNING: this option is unsafe and will leave you in an unrecoverable state if something fails during the merge</dd>
</dl>
