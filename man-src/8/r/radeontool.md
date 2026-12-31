---
title: "radeontool(8)"
name: "radeontool"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radeontool/"
description: "radeontool – utility to get/set registers and to control backlight on radeon based laptops"
---

<p>radeontool – utility to get/set registers and to control backlight on radeon based laptops</p> <h2>SYNOPSIS</h2>
<pre><code>radeontool [option] [command]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>radeontool</b> command.</p>
<p>This manual page was written for the <b>Debian</b> distribution because the original program does not have a manual page.</p>
<p><b>radeontool</b> is a program that switches on/off backlight and external output on ATI Radeon based laptops, and is able to list or set register values.</p> <h2>COMMANDS</h2>
<p>You can specify one of the following commands:</p>
<dl> 
<dt><b>dac [on|off]</b> </dt> 
<dd>Power down the external video output</dd> 
<dt><b>light [on|off]</b> </dt> 
<dd>Power down the backlight</dd> 
<dt><b>stretch [on|off|vert|horiz|auto|manual]</b> </dt> 
<dd>Adjusts stretching for resolution mismatch</dd> 
<dt><b>regs</b> </dt> 
<dd>Show a listing of some random registers</dd> 
<dt><b>regmatch [pattern]</b> </dt> 
<dd>Show registers matching wildcard pattern</dd> 
<dt><b>regset [pattern] [value]</b> </dt> 
<dd>Set registers matching wildcard pattern</dd>
</dl> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>--debug</b> </dt> 
<dd>Show a little debug info</dd> 
<dt><b>--skip=n</b> </dt> 
<dd>Skips the first n cards and acts on the n+1</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Luigi Gangitano luigi@debian.org for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
