---
title: "bp5dbg(1)"
name: "bp5dbg"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp5dbg/"
description: "bp5dbg – ADIOS2 utility"
---

<p>bp5dbg – ADIOS2 utility</p> <h2>DESCRIPTION</h2>
<p>usage: bp5dbg [-h] [--verbose] [--no-indextable] [--no-metadata]</p>
<dl> 
 
<dd>[--no-metametadata] [--no-data] FILE</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>FILE</dt> 
<dd>Name of the input file (.bp, .bp/md.idx, .bp/md.0 or .bp/data.XXX)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>More verbosity</dd> 
<dt><b>--no-indextable</b>, <b>-x</b></dt> 
<dd>Do not print index table md.idx</dd> 
<dt><b>--no-metadata</b>, <b>-m</b></dt> 
<dd>Do not print metadata md.0</dd> 
<dt><b>--no-metametadata</b>, <b>-M</b></dt> 
<dd>Do not print meta-metadata mmd.0</dd> 
<dt><b>--no-data</b>, <b>-d</b></dt> 
<dd>Do not print data data.*</dd>
</dl>
