---
title: "aranym(1)"
name: "aranym"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aranym/"
description: "ARAnyM – Atari Running on Any Machine"
---

<p>ARAnyM – Atari Running on Any Machine</p> <h2>SYNOPSIS</h2>
<pre><code>aranym [options]</code></pre><h2>DESCRIPTION</h2>
<p>The main goal of the <b>ARAnyM</b> project is to create a virtual machine that would allow everyone to install, use and improve Atari ST/TT/Falcon/clones operating systems and their applications.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For more information see project documentation.</p>
<dl> 
<dt><b>-a, --floppy NAME</b></dt> 
<dd>floppy image file NAME</dd> 
<dt><b>-N, --nomouse</b></dt> 
<dd>don't grab mouse at startup</dd> 
<dt><b>-f, --fullscreen</b></dt> 
<dd>start in fullscreen</dd> 
<dt><b>-v, --refresh &lt;X&gt;</b></dt> 
<dd>VIDEL refresh rate in VBL (default 2)</dd> 
<dt><b>-r, --resolution &lt;X&gt;</b></dt> 
<dd>boot in X color depth [1,2,4,8,16]</dd> 
<dt><b>-m, --monitor &lt;X&gt;</b></dt> 
<dd>attached monitor: 0 = VGA, 1 = TV</dd> 
<dt><b>-d, --disk CHAR:ROOTPATH</b></dt> 
<dd>METADOS filesystem assignment e.g. d:/atari/d_drive</dd> 
<dt><b>-c, --config FILE</b></dt> 
<dd>read different configuration file</dd> 
<dt><b>-s, --save</b></dt> 
<dd>save configuration file</dd> 
<dt><b>-h, --help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V, --version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-F, --fastram SIZE</b></dt> 
<dd>FastRAM size (in MB)</dd> 
<dt><b>-D, --debug</b></dt> 
<dd>start debugger (if compiled in)</dd> 
<dt><b>-e, --emutos</b></dt> 
<dd>prefer EmuTOS for booting (normally prefers TOS)</dd> 
<dt><b>-l, --lilo</b></dt> 
<dd>boot linux kernel directly</dd> 
<dt><b>-S, --swap-ide</b></dt> 
<dd>swap IDE drives for this session</dd> 
<dt><b>-G, --gui</b></dt> 
<dd>open up SETUP GUI at ARAnyM startup</dd> 
<dt><b>-P &lt;X,Y&gt;</b></dt> 
<dd>position ARAnyM window on screen (enter coordinates for upper left corner)</dd> 
<dt><b>-k &lt;CC&gt;</b></dt> 
<dd>pre-set selected keyboard layout and system language into NVRAM (CC is ISO country code)</dd> 
<dt><b>-H, --halt</b></dt> 
<dd>halt ARAnyM when linux-m68k guest system tries to reboot</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/aranym</b> <br/> Directory with further reading.</p>
<p><b>/usr/share/aranym</b> <br/> Directory with some useful tools and utilities.</p>
<p><b>https://aranym.github.io/</b> <br/> Project web page.</p> <h2>NOTE</h2>
<p>For proper use of this package you will need image of Atari Falcon TOS ROM image file or you can use open source ROM image from EmuTOS project at http://emutos.sf.net</p> <h2>AUTHOR</h2>
<p>This manual page was written by Antonin Kral &lt;A.Kral@sh.cvut.cz&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
