---
title: "srt-deduplicate(1)"
name: "srt-deduplicate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-deduplicate/"
description: "srt-deduplicate – SRT subtitle processing tool"
---

<p>srt-deduplicate – SRT subtitle processing tool</p> <h2>DESCRIPTION</h2>
<p>usage: srt deduplicate [-h] [--input FILE] [--output FILE] [--inplace]</p>
<dl> 
<dt>[--no-strict] [--debug] [--ignore-parsing-errors]</dt> 
<dd>[--encoding ENCODING] [-t MILLISECONDS]</dd>
</dl>
<p>Deduplicate repeated subtitles.</p> <h3>options:</h3>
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
<dt><b>-t</b>, <b>--ms</b> MILLISECONDS</dt> 
<dd>how many milliseconds distance a subtitle start time must be within of another to be considered a duplicate (default: 5000ms)</dd>
</dl> <h3>examples:</h3>
<dl> 
 
<dd>Remove duplicated subtitles within 5 seconds of each other</dd> 
 
<dd>$ srt deduplicate -i duplicated.srt</dd> 
 
<dd>Remove duplicated subtitles within 500 milliseconds of each other</dd> 
 
<dd>$ srt deduplicate -t 500 -i duplicated.srt</dd> 
 
<dd>Remove duplicated subtitles regardless of temporal proximity</dd> 
 
<dd>$ srt deduplicate -t 0 -i duplicated.srt</dd>
</dl>
