---
title: "llama-gguf-hash(1)"
name: "llama-gguf-hash"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llama-gguf-hash/"
description: "llama-gguf-hash – llama-gguf-hash"
---

<p>llama-gguf-hash – llama-gguf-hash</p> <h2>DESCRIPTION</h2>
<p>usage: llama-gguf-hash [options] GGUF_IN</p>
<p>Hash a GGUF file options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--xxh64</b></dt> 
<dd>use xxh64 hash</dd> 
<dt><b>--sha1</b></dt> 
<dd>use sha1 hash</dd> 
<dt><b>--sha256</b></dt> 
<dd>use sha256 hash</dd> 
<dt><b>--all</b></dt> 
<dd>use all hash</dd> 
<dt><b>--no-layer</b></dt> 
<dd>exclude per layer hash</dd> 
<dt><b>--uuid</b></dt> 
<dd>generate UUIDv5 ID</dd> 
<dt><b>-c</b>, <b>--check</b> &lt;manifest&gt;</dt> 
<dd>verify against a manifest</dd>
</dl>
