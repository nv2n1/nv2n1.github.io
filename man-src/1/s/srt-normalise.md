---
title: "srt-normalise(1)"
name: "srt-normalise"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-normalise/"
description: "srt-normalise – SRT subtitle processing tool"
---

<p>srt-normalise – SRT subtitle processing tool</p> <h2>DESCRIPTION</h2>
<p>usage: srt normalise [-h] [--input FILE] [--output FILE] [--inplace] [--debug]</p>
<dl> 
 
<dd>[--ignore-parsing-errors] [--encoding ENCODING]</dd>
</dl>
<p>Takes a badly formatted SRT file and outputs a strictly valid one.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--input</b>, <b>-i</b> FILE</dt> 
<dd>the file to process (default: stdin)</dd> 
<dt><b>--output</b>, <b>-o</b> FILE</dt> 
<dd>the file to write to (default: stdout)</dd> 
<dt><b>--inplace</b>, <b>-p</b></dt> 
<dd>modify file in place</dd> 
<dt><b>--debug</b></dt> 
<dd>enable debug logging</dd> 
<dt><b>--ignore-parsing-errors</b>, <b>-c</b></dt> 
<dd>try to keep going, even if there are parsing errors</dd> 
<dt><b>--encoding</b>, <b>-e</b> ENCODING</dt> 
<dd>the encoding to read/write files in (default: utf8)</dd>
</dl> <h3>examples:</h3>
<dl> 
 
<dd>Normalise a subtitle</dd> 
 
<dd>$ srt normalise -i bad.srt -o good.srt</dd>
</dl>
