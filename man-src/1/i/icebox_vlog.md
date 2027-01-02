---
title: "icebox_vlog(1)"
name: "icebox_vlog"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icebox_vlog/"
description: "icebox_vlog – convert bitstream in .txt format to verilog"
---

<p><b>icebox_vlog </b>- convert bitstream in .txt format to verilog <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>icebox_vlog [options] [bitmap.txt]</code></pre><h2>DESCRIPTIOIN</h2>
<p>This tools converts a bitstream in .txt format (already converted with iceunpack) to a Verilog representation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-s</b></b></dt> 
<dd>strip comments from output</dd> 
<dt><b><b>-S</b></b></dt> 
<dd>strip comments about interconn wires from output</dd> 
<dt><b><b>-l</b></b></dt> 
<dd>convert io tile port names to chip pin numbers</dd> 
<dt><b><b>-L</b></b></dt> 
<dd>lookup symbol names (using .sym statements in input)</dd> 
<dt><b><b>-n</b> &lt;module-name&gt;</b></dt> 
<dd>name for the exported module (default: &quot;chip&quot;)</dd> 
<dt><b><b>-p</b> &lt;pcf-file&gt;</b></dt> 
<dd>use the set_io command from the specified pcf file</dd> 
<dt><b><b>-P</b> &lt;pcf-file&gt;</b></dt> 
<dd>like <b>-p</b>, enable some hacks for pcf files created by the iCEcube2 placer.</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>collect multi-bit ports</dd> 
<dt><b><b>-R</b></b></dt> 
<dd>enable IeRen database checks</dd> 
<dt><b><b>-D</b></b></dt> 
<dd>enable exactly-one-driver checks</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Ruben Undheim &lt;ruben.undheim@gmail.com&gt; for the Debian project (and may be used by others). <br/>
</p>
