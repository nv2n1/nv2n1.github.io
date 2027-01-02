---
title: "srt-play(1)"
name: "srt-play"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-play/"
description: "srt-play – SRT subtitle processing tool"
---

<p>srt-play – SRT subtitle processing tool</p> <h2>DESCRIPTION</h2>
<p>usage: srt play [-h] [--input FILE] [--no-strict] [--debug]</p>
<dl> 
 
<dd>[--ignore-parsing-errors] [--encoding ENCODING]</dd>
</dl>
<p>Play subtitles with correct timing to stdout.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--input</b>, <b>-i</b> FILE</dt> 
<dd>the file to process (default: stdin)</dd> 
<dt><b>--no-strict</b></dt> 
<dd>allow blank lines in output, your media player may explode</dd> 
<dt><b>--debug</b></dt> 
<dd>enable debug logging</dd> 
<dt><b>--ignore-parsing-errors</b>, <b>-c</b></dt> 
<dd>try to keep going, even if there are parsing errors</dd> 
<dt><b>--encoding</b>, <b>-e</b> ENCODING</dt> 
<dd>the encoding to read/write files in (default: utf8)</dd>
</dl> <h3>examples:</h3>
<dl> 
 
<dd>Play a subtitle</dd> 
 
<dd>$ srt play -i foo.srt</dd>
</dl>
