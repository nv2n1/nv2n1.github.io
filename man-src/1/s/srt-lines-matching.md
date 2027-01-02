---
title: "srt-lines-matching(1)"
name: "srt-lines-matching"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-lines-matching/"
description: "srt-lines-matching – SRT subtitle processing tool"
---

<p>srt-lines-matching – SRT subtitle processing tool</p> <h2>DESCRIPTION</h2>
<p>usage: srt lines-matching [-h] [--input FILE] [--output FILE] [--inplace]</p>
<dl> 
<dt>[--no-strict] [--debug] [--ignore-parsing-errors]</dt> 
<dd>[--encoding ENCODING] <b>-f</b> FUNC [-m MODULE] [-s] [-v]</dd>
</dl>
<p>Filter subtitles that match or don't match a particular pattern.</p> <h3>options:</h3>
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
<dt><b>-f</b>, <b>--func</b> FUNC</dt> 
<dd>a function to use to match lines</dd> 
<dt><b>-m</b>, <b>--module</b> MODULE</dt> 
<dd>modules to import in the function context</dd> 
<dt><b>-s</b>, <b>--per-subtitle</b></dt> 
<dd>match the content of each subtitle, not each line</dd> 
<dt><b>-v</b>, <b>--invert</b></dt> 
<dd>invert matching <b>--</b> only match lines returning False</dd>
</dl> <h3>examples:</h3>
<dl> 
 
<dd>Only include Chinese lines</dd> 
 
<dd>$ srt lines-matching -m hanzidentifier -f hanzidentifier.has_chinese</dd> 
 
<dd>Exclude all lines which only contain numbers</dd> 
 
<dd>$ srt lines-matching -v -f 'lambda x: x.isdigit()'</dd>
</dl>
