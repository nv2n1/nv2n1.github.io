---
title: "gguf-set-metadata(1)"
name: "gguf-set-metadata"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gguf-set-metadata/"
description: "gguf-set-metadata – gguf-set-metadata"
---

<p>gguf-set-metadata – gguf-set-metadata</p> <h2>DESCRIPTION</h2>
<p>usage: gguf-set-metadata [-h] [--dry-run] [--force] [--verbose]</p>
<dl> 
 
<dd>model key value</dd>
</dl>
<p>Set a simple value in GGUF file metadata</p> <h3>positional arguments:</h3>
<dl> 
<dt>model</dt> 
<dd>GGUF format model filename</dd> 
<dt>key</dt> 
<dd>Metadata key to set</dd> 
<dt>value</dt> 
<dd>Metadata value to set</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Don't actually change anything</dd> 
<dt><b>--force</b></dt> 
<dd>Change the field without confirmation</dd> 
<dt><b>--verbose</b></dt> 
<dd>increase output verbosity</dd>
</dl>
