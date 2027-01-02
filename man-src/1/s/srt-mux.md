---
title: "srt-mux(1)"
name: "srt-mux"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-mux/"
description: "srt-mux – SRT subtitle processing tool"
---

<p>srt-mux – SRT subtitle processing tool</p> <h2>DESCRIPTION</h2>
<p>usage: srt mux [-h] <b>--input</b> FILE [--output FILE] [--no-strict] [--debug]</p>
<dl> 
 
<dd>[--ignore-parsing-errors] [--encoding ENCODING] [--ms MILLISECONDS] [-w WIDTH] [-t] [--no-time-matching]</dd>
</dl>
<p>Merge multiple subtitles together into one.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--input</b>, <b>-i</b> FILE</dt> 
<dd>the files to process</dd> 
<dt><b>--output</b>, <b>-o</b> FILE</dt> 
<dd>the file to write to (default: stdout)</dd> 
<dt><b>--no-strict</b></dt> 
<dd>allow blank lines in output, your media player may explode</dd> 
<dt><b>--debug</b></dt> 
<dd>enable debug logging</dd> 
<dt><b>--ignore-parsing-errors</b>, <b>-c</b></dt> 
<dd>try to keep going, even if there are parsing errors</dd> 
<dt><b>--encoding</b>, <b>-e</b> ENCODING</dt> 
<dd>the encoding to read/write files in (default: utf8)</dd> 
<dt><b>--ms</b> MILLISECONDS</dt> 
<dd>if subs being muxed are within this number of milliseconds of each other, they will have their times matched (default: 600)</dd> 
<dt><b>-w</b>, <b>--width</b> WIDTH</dt> 
<dd>how many subs to consider for time matching at once (default: 5)</dd> 
<dt><b>-t</b>, <b>--top-and-bottom</b></dt> 
<dd>use SSA-style tags to place files at the top and bottom, respectively. Turns off time matching</dd> 
<dt><b>--no-time-matching</b></dt> 
<dd>don't try to do time matching for close subtitles (see <b>--ms</b>)</dd>
</dl> <h3>examples:</h3>
<dl> 
 
<dd>Merge English and Chinese subtitles</dd> 
 
<dd>$ srt mux -i eng.srt -i chs.srt -o both.srt</dd> 
 
<dd>Merge subtitles, with one on top and one at the bottom</dd> 
 
<dd>$ srt mux -t -i eng.srt -i chs.srt -o both.srt</dd>
</dl>
