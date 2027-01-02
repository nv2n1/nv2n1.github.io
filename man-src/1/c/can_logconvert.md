---
title: "can_logconvert(1)"
name: "can_logconvert"
section: "1"
letter: "c"
url: "/docs/linux/man/1-can_logconvert/"
description: "can_logconvert – convert a log file from one format to another"
---

<p>can_logconvert – convert a log file from one format to another</p> <h2>DESCRIPTION</h2>
<p>usage: can_logconvert [-h] [-s FILE_SIZE] INFILE OUTFILE</p>
<p>Convert a log file from one format to another.</p> <h3>positional arguments:</h3>
<dl> 
<dt>INFILE</dt> 
<dd>Input filename. The type is dependent on the suffix, see can.LogReader.</dd> 
<dt>OUTFILE</dt> 
<dd>Output filename. The type is dependent on the suffix, see can.Logger.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-s</b>, <b>--file_size</b> FILE_SIZE</dt> 
<dd>Maximum file size in bytes. Rotate log file when size threshold is reached.</dd>
</dl>
