---
title: "llvm-size(1)"
name: "llvm-size"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-size/"
description: "llvm-size – manual page for llvm-size 22"
---

<p>llvm-size – manual page for llvm-size 22</p> <h2>DESCRIPTION</h2>
<p>OVERVIEW: LLVM object size dumper</p>
<p>USAGE: build-llvm/tools/clang/stage2-bins/bin/llvm-size [options] &lt;input object files&gt;</p> <h3>OPTIONS:</h3>
<dl> 
<dt><b>-A</b></dt> 
<dd>Alias for <b>--format</b></dd> 
<dt><b>-B</b></dt> 
<dd>Alias for <b>--format</b></dd> 
<dt><b>--common</b></dt> 
<dd>Print common symbols in the ELF file. When using Berkeley format, this is added to bss</dd> 
<dt><b>-d</b></dt> 
<dd>Alias for <b>--radix</b>=<i>10</i></dd>
</dl>
<p><b>--format=</b>&lt;value&gt; Specify output format</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display this help</dd> 
<dt><b>-h</b></dt> 
<dd>Alias for <b>--help</b></dd> 
<dt><b>-m</b></dt> 
<dd>Alias for <b>--format</b></dd> 
<dt><b>-o</b></dt> 
<dd>Alias for <b>--radix</b>=<i>8</i></dd> 
<dt><b>--radix=</b>&lt;value&gt;</dt> 
<dd>Print size in radix</dd> 
<dt><b>--totals</b></dt> 
<dd>Print totals of all objects - Berkeley format only</dd> 
<dt><b>-t</b></dt> 
<dd>Alias for <b>--totals</b></dd> 
<dt><b>--version</b></dt> 
<dd>Display the version</dd> 
<dt><b>-x</b></dt> 
<dd>Alias for <b>--radix</b>=<i>16</i></dd>
</dl> <h3>OPTIONS (Mach-O specific):</h3>
<dl> 
<dt><b>--arch=</b>&lt;value&gt;</dt> 
<dd>architecture(s) from a Mach-O file to dump</dd>
</dl>
<p><b>--exclude-pagezero</b> Do not include __PAGEZERO segment in totals</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>When format is darwin, use long format to include addresses and offsets</dd>
</dl>
<p>Pass @FILE as argument to read options from FILE.</p>
