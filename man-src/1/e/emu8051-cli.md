---
title: "emu8051-cli(1)"
name: "emu8051-cli"
section: "1"
letter: "e"
url: "/docs/linux/man/1-emu8051-cli/"
description: "emu8051 – Simulator/emulator for the Intel 8051 family of microcontrollers"
---

<p>emu8051 – Simulator/emulator for the Intel 8051 family of microcontrollers</p>
 <h2>SYNOPSIS</h2>
<pre><code>emu8051 [OPTION]... [FILENAME]</code></pre><h2>DESCRIPTION</h2>
<p><b>emu8051</b> is a simulator/emulator for the Intel 8051 family of microcontrollers. It is available in two versions: a console (text-only) version and a graphical version (using the GTK+ toolkit). This is an Open-Source project. The program can load Intel HEX files.</p>
<p>Once loaded, a program can be run (it will run indefinitely or until a breakpoint is encountered). You can also use the STEP button to execute only a single instruction at a time and see the effects on registers and memory.</p>
<p>It is written in C++, and uses Perl scripts to generate automatically C++ functions corresponding to each assembly instruction of the 8051 microcontroller.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>display usage and exit</dd> 
<dt><b>-version</b></dt> 
<dd>output version information and exit  </dd>
</dl> <h2>CREDITS</h2>
<p><b>emu8051</b> was originally written by Jonathan St-André, Hugo Villeneuve &lt;hugo@hugovil.com&gt; and Pascal Fecteau.</p>
 <h2>COPYRIGHT</h2>
<p><b>emu8051</b> is free; anyone may redistribute it to anyone under the terms stated in the GNU General Public License. A copy of the license is included in the <b>emu8051</b> distribution. You can also browse it online at <i>http://www.gnu.org/copyleft/gpl.html</i></p>
