---
title: "srt-linear-timeshift(1)"
name: "srt-linear-timeshift"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-linear-timeshift/"
description: "srt-linear-timeshift – SRT subtitle processing tool"
---

<p>srt-linear-timeshift – SRT subtitle processing tool</p> <h2>DESCRIPTION</h2>
<p>usage: srt linear-timeshift [-h] [--input FILE] [--output FILE] [--inplace]</p>
<dl> 
<dt>[--no-strict] [--debug] [--ignore-parsing-errors]</dt> 
<dd>[--encoding ENCODING] <b>--from-start</b> FROM_START <b>--to-start</b> TO_START <b>--from-end</b> FROM_END <b>--to-end</b> TO_END</dd>
</dl>
<p>Perform linear time correction on a subtitle.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--input</b>, <b>-i</b> FILE</dt> 
<dd>the file to process (default: stdin)</dd> 
<dt><b>--output</b>, <b>-o</b> FILE</dt> 
<dd>the file to write to (default: stdout)</dd> 
<dt><b>--inplace</b>, <b>-p</b></dt> 
<dd>modify file in place</dd> 
<dt><b>--no-strict</b></dt> 
<dd>allow blank lines in output, your media player may explode</dd> 
<dt><b>--debug</b></dt> 
<dd>enable debug logging</dd> 
<dt><b>--ignore-parsing-errors</b>, <b>-c</b></dt> 
<dd>try to keep going, even if there are parsing errors</dd> 
<dt><b>--encoding</b>, <b>-e</b> ENCODING</dt> 
<dd>the encoding to read/write files in (default: utf8)</dd> 
<dt><b>--from-start</b>, <b>--f1</b> FROM_START</dt> 
<dd>the first desynchronised timestamp</dd> 
<dt><b>--to-start</b>, <b>--t1</b> TO_START</dt> 
<dd>the first synchronised timestamp</dd> 
<dt><b>--from-end</b>, <b>--f2</b> FROM_END</dt> 
<dd>the second desynchronised timestamp</dd> 
<dt><b>--to-end</b>, <b>--t2</b> TO_END</dt> 
<dd>the second synchronised timestamp</dd>
</dl> <h3>examples:</h3>
<dl> 
 
<dd>Stretch out a subtitle so that second 1 is 1, 2 is 3, 3 is 5, etc</dd> 
 
<dd>$ srt linear-timeshift --f1 00:00:01,000 --t1 00:00:01,000 --f2 00:00:02,000 --t2 00:00:03,000</dd>
</dl>
