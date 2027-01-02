---
title: "gguf-dump(1)"
name: "gguf-dump"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gguf-dump/"
description: "gguf-dump – gguf-dump"
---

<p>gguf-dump – gguf-dump</p> <h2>DESCRIPTION</h2>
<p>usage: gguf-dump [-h] [--no-tensors] [--json] [--json-array] [--data-offset]</p>
<dl> 
 
<dd>[--data-alignment] [--markdown] [--verbose] model</dd>
</dl>
<p>Dump GGUF file metadata</p> <h3>positional arguments:</h3>
<dl> 
<dt>model</dt> 
<dd>GGUF format model filename</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--no-tensors</b></dt> 
<dd>Don't dump tensor metadata</dd> 
<dt><b>--json</b></dt> 
<dd>Produce JSON output</dd> 
<dt><b>--json-array</b></dt> 
<dd>Include full array values in JSON output (long)</dd> 
<dt><b>--data-offset</b></dt> 
<dd>Start of data offset</dd> 
<dt><b>--data-alignment</b></dt> 
<dd>Data alignment applied globally to data field</dd> 
<dt><b>--markdown</b></dt> 
<dd>Produce markdown output</dd> 
<dt><b>--verbose</b></dt> 
<dd>increase output verbosity</dd>
</dl>
