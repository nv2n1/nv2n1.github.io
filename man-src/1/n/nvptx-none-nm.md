---
title: "nvptx-none-nm(1)"
name: "nvptx-none-nm"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvptx-none-nm/"
description: "nvptx-none-nm – \"linker\" for PTX"
---

<p>nvptx-none-nm – &quot;linker&quot; for PTX</p> <h2>SYNOPSIS</h2>
<pre><code>nvptx-none-nm [option...] [files...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-B</b></dt> 
<dd>Same as <b>--format</b>=<i>bsd</i></dd> 
<dt><b>-f</b>, <b>--format</b>=<i>FORMAT</i></dt> 
<dd>Use the output format FORMAT. FORMAT can be `bsd'.</dd> 
<dt><b>-n</b>, <b>--numeric-sort</b></dt> 
<dd>Sort symbols numerically by address</dd> 
<dt><b>-p</b>, <b>--no-sort</b></dt> 
<dd>Do not sort the symbols</dd> 
<dt><b>-r</b>, <b>--reverse-sort</b></dt> 
<dd>Reverse the sense of the sort</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress &quot;no symbols&quot; diagnostic</dd> 
<dt><b>--help</b></dt> 
<dd>Print this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print version number and exit</dd>
</dl>
<p>If no files are given, `a.out' is defaulted.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/SourceryTools/nvptx-tools/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 The nvptx-tools Developers License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; This program is free software; you may redistribute it under the terms of the GNU General Public License version 3 or later. This program has absolutely no warranty.</p>
