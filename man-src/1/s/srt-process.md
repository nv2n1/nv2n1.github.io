---
title: "srt-process(1)"
name: "srt-process"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-process/"
description: "srt-process – SRT subtitle processing tool"
---

<p>srt-process – SRT subtitle processing tool</p> <h2>DESCRIPTION</h2>
<p>usage: srt process [-h] [--input FILE] [--output FILE] [--inplace]</p>
<dl> 
 
<dd>[--no-strict] [--debug] [--ignore-parsing-errors] [--encoding ENCODING] <b>-f</b> FUNC [-m MODULE]</dd>
</dl>
<p>Process subtitle text content using arbitrary Python code.</p> <h3>options:</h3>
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
<dd>a function to use to process lines</dd> 
<dt><b>-m</b>, <b>--module</b> MODULE</dt> 
<dd>modules to import in the function context</dd>
</dl> <h3>examples:</h3>
<dl> 
 
<dd>Strip HTML-like symbols from a subtitle</dd> 
 
<dd>$ srt process -m re -f 'lambda sub: re.sub(&quot;&lt;[^&lt;]+?&gt;&quot;, &quot;&quot;, sub)'</dd>
</dl>
