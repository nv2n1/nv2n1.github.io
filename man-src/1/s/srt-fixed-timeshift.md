---
title: "srt-fixed-timeshift(1)"
name: "srt-fixed-timeshift"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-fixed-timeshift/"
description: "srt-fixed-timeshift – SRT subtitle processing tool"
---

<p>srt-fixed-timeshift – SRT subtitle processing tool</p> <h2>DESCRIPTION</h2>
<p>usage: srt fixed-timeshift [-h] [--input FILE] [--output FILE] [--inplace]</p>
<dl> 
<dt>[--no-strict] [--debug] [--ignore-parsing-errors]</dt> 
<dd>[--encoding ENCODING] <b>--seconds</b> SECONDS</dd>
</dl>
<p>Shifts a subtitle by a fixed number of seconds.</p> <h3>options:</h3>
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
<dt><b>--seconds</b> SECONDS</dt> 
<dd>how many seconds to shift</dd>
</dl> <h3>examples:</h3>
<dl> 
 
<dd>Make all subtitles 5 seconds later</dd> 
 
<dd>$ srt fixed-timeshift --seconds 5</dd> 
 
<dd>Make all subtitles 5 seconds earlier</dd> 
 
<dd>$ srt fixed-timeshift --seconds -5</dd>
</dl>
