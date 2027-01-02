---
title: "nvptx-none-as(1)"
name: "nvptx-none-as"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvptx-none-as/"
description: "nvptx-none-as – \"assembler\" for PTX"
---

<p>nvptx-none-as – &quot;assembler&quot; for PTX</p> <h2>SYNOPSIS</h2>
<pre><code>nvptx-none-as [option...] [asmfile]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b> TARGET</dt> 
<dd>Override target architecture used for verification (default: deduce from input's preamble)</dd> 
<dt><b>-o</b> FILE</dt> 
<dd>Write output to FILE</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose</dd> 
<dt><b>--verify</b></dt> 
<dd>Verify output for PTX compliance</dd> 
<dt>[default]</dt> 
<dd>If possible, verify output for PTX compliance</dd> 
<dt><b>--no-verify</b></dt> 
<dd>Don't verify output for PTX compliance</dd> 
<dt><b>--help</b></dt> 
<dd>Print this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print version number and exit</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;https://github.com/SourceryTools/nvptx-tools/issues&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 The nvptx-tools Developers License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; This program is free software; you may redistribute it under the terms of the GNU General Public License version 3 or later. This program has absolutely no warranty.</p>
