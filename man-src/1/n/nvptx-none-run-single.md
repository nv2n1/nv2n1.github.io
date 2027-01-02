---
title: "nvptx-none-run-single(1)"
name: "nvptx-none-run-single"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvptx-none-run-single/"
description: "nvptx-none-run – run PTX binaries locked, compiled with -mmainkernel"
---

<p>nvptx-none-run – run PTX binaries locked, compiled with -mmainkernel</p> <h2>SYNOPSIS</h2>
<pre><code>nvptx-none-run [option...] program [argument...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-S</b>, <b>--stack-size</b> N</dt> 
<dd>Set per-lane GPU stack size to N (default: auto)</dd> 
<dt><b>-H</b>, <b>--heap-size</b> N</dt> 
<dd>Set GPU heap size to N (default: 256 MiB)</dd> 
<dt><b>-L</b>, <b>--lanes</b> N</dt> 
<dd>Launch N lanes (for testing gcc <b>-muniform-simt</b>)</dd> 
<dt><b>-O</b>, <b>--optlevel</b> N</dt> 
<dd>Pass PTX JIT option to set optimization level N</dd> 
<dt><b>-g</b>, <b>--lineinfo</b></dt> 
<dd>Pass PTX JIT option to generate line information</dd> 
<dt><b>-G</b>, <b>--debuginfo</b></dt> 
<dd>Pass PTX JIT option to generate debug information</dd> 
<dt><b>--help</b></dt> 
<dd>Print this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print version number and exit</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/SourceryTools/nvptx-tools/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 The nvptx-tools Developers License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; This program is free software; you may redistribute it under the terms of the GNU General Public License version 3 or later. This program has absolutely no warranty.</p>
