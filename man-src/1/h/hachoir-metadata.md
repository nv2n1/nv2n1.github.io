---
title: "hachoir-metadata(1)"
name: "hachoir-metadata"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hachoir-metadata/"
description: "Metadata – extract meta-datas from a file"
---

<p>Metadata – extract meta-datas from a file</p> <h2>DESCRIPTION</h2>
<p>usage: hachoir-metadata [options] files</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
<dd>Metadata:</dd> 
 
<dd>Option of metadata extraction and display</dd></dl>
<dl> 
<dt><b>--type</b></dt> 
<dd>Only display file type (description)</dd> 
<dt><b>--mime</b></dt> 
<dd>Only display MIME type</dd> 
<dt><b>--level</b>=<i>LEVEL</i></dt> 
<dd>Quantify of information to display from 1 to 9 (9 is the maximum)</dd> 
<dt><b>--raw</b></dt> 
<dd>Raw output</dd> 
<dt><b>--bench</b></dt> 
<dd>Run benchmark</dd> 
<dt><b>--parser-list</b></dt> 
<dd>List all parsers then exit</dd> 
<dt><b>--profiler</b></dt> 
<dd>Run profiler</dd> 
<dt><b>--version</b></dt> 
<dd>Display version and exit</dd> 
<dt><b>--quality</b>=<i>QUALITY</i></dt> 
<dd>Information quality (0.0=fastest, 1.0=best, and default is 0.5)</dd> 
<dt><b>--maxlen</b>=<i>MAXLEN</i></dt> 
<dd>Maximum string length in characters, 0 means unlimited (default: 300)</dd>
<dd>Hachoir library:</dd> 
 
<dd>Configure Hachoir library</dd></dl>
<dl> 
<dt><b>--verbose</b></dt> 
<dd>Verbose mode</dd> 
<dt><b>--log</b>=<i>LOG</i></dt> 
<dd>Write log in a file</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet mode (don't display warning)</dd> 
<dt><b>--debug</b></dt> 
<dd>Debug mode</dd>
</dl>
