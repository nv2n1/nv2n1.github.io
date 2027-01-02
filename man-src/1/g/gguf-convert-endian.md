---
title: "gguf-convert-endian(1)"
name: "gguf-convert-endian"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gguf-convert-endian/"
description: "gguf-convert-endian – gguf-convert-endian"
---

<p>gguf-convert-endian – gguf-convert-endian</p> <h2>DESCRIPTION</h2>
<p>usage: gguf-convert-endian [-h] [--dry-run] [--verbose]</p>
<dl> 
 
<dd>model {big,little,native}</dd>
</dl>
<p>Convert GGUF file byte order</p> <h3>positional arguments:</h3>
<dl> 
<dt>model</dt> 
<dd>GGUF format model filename</dd> 
<dt>{big,little,native}</dt> 
<dd>Requested byte order</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Don't actually change anything</dd> 
<dt><b>--verbose</b></dt> 
<dd>increase output verbosity</dd>
</dl>
